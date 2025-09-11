"""
cyber_search_engine.py
----------------------
محرك البحث الشامل الذي يجمع بين تقنيات Scraping والطلبات المتزامنة (async)
للولوج إلى مصادر متعددة:
  1. محركات بحث الدارك ويب (مثل: Torch, Not Evil, Ahmia, DarkSearch).
  2. مواقع تسريب المعلومات وقواعد البيانات (مثل: Pastebin, LeakArchive, Shodan, NVD, Exploit-DB).
  3. وسائل التواصل الاجتماعي.
  4. مصادر إضافية: Censys، FOFA، IntelligenceX.
  
تمت إضافة نظام تخزين مؤقت (Cache) وإدارة للطلبات المتزامنة.
"""

import time
import json
import random
import logging
import aiohttp
import asyncio
import re
import requests
import base64
from bs4 import BeautifulSoup
from urllib.parse import quote, urlparse

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from fake_useragent import UserAgent
from playwright.async_api import async_playwright

try:
    from aiohttp_socks import ProxyConnector
except ImportError:
    logging.error("Please install aiohttp_socks: pip install aiohttp-socks")
    raise

PLAYWRIGHT_TIMEOUT = 90000

# إعدادات API – تم استبدال القيم الافتراضية بمفاتيح موجودة في Config.API_KEYS
GOOGLE_API_KEY = "AIzaSyASoAvSdCgkdU3r1MrDnaYK4XedQeQKQFc"
GOOGLE_CX = "264c0641a8efe4cb1"

SHODAN_API_KEY = "TMRxKrZXrknOJ0Hcw1KTCYn6c9rbUNtL"
DEHASHED_API_KEY = "YOUR_DEHASHED_API_KEY"
HIBP_API_KEY = "YOUR_HIBP_API_KEY"

class CyberSearchEngine:
    """
    محرك البحث الشامل.
    """
    def __init__(self, settings):
        from .config import Config
        self.Config = Config
        self.settings = settings
        self.proxies = []
        self.user_agents = UserAgent()
        self.proxy_lock = asyncio.Lock()
        self.ssl_context = Config.SSL_CONTEXT
        self.driver_pool = []
        self.max_drivers = 3
        self.requests_session = None

        self.cache = {}
        self.cache_timestamp = {}
        self.cache_ttl = self.settings.get("cache_ttl") or 3600

        self.semaphore = asyncio.Semaphore(self.settings.get("max_concurrent_tasks") or 5)

    async def __aenter__(self):
        connector = aiohttp.TCPConnector(loop=asyncio.get_event_loop(), resolver=None)
        self.requests_session = aiohttp.ClientSession(connector=connector)
        return self

    async def __aexit__(self, exc_type, exc, tb):
        if self.requests_session:
            await self.requests_session.close()
        for driver in self.driver_pool:
            try:
                driver.quit()
            except Exception:
                pass

    async def update_proxies(self):
        async with self.proxy_lock:
            fresh_proxies = []
            connector = aiohttp.TCPConnector(loop=asyncio.get_event_loop(), resolver=None)
            async with aiohttp.ClientSession(connector=connector) as session:
                for url in self.Config.PROXY_SOURCES:
                    try:
                        async with session.get(url, timeout=15) as resp:
                            if resp.status == 200:
                                text_resp = await resp.text()
                                fresh_proxies += text_resp.splitlines()
                    except Exception as e:
                        logging.warning(f"Failed to fetch proxies from {url}: {e}")
                        continue
            tasks = [self.health_check_proxy(p) for p in fresh_proxies]
            results = await asyncio.gather(*tasks)
            self.proxies = [p for p, valid in zip(fresh_proxies, results) if valid]
            logging.info(f"Active proxies: {len(self.proxies)}")

    async def health_check_proxy(self, proxy):
        try:
            async with self.requests_session.get(
                'https://example.com',
                proxy=f'http://{proxy}',
                timeout=7,
                ssl=self.ssl_context
            ) as response:
                return response.status == 200
        except Exception as e:
            logging.debug(f"Proxy {proxy} failed: {e}")
            return False

    def get_driver(self):
        if len(self.driver_pool) >= self.max_drivers:
            return random.choice(self.driver_pool)
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_argument("--headless=new")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("--disable-webgl")
        chrome_options.add_argument("--disable-software-rasterizer")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-extensions")
        chrome_options.add_argument("--disable-infobars")
        chrome_options.add_argument("--disable-browser-side-navigation")
        chrome_options.add_argument("--disable-features=VizDisplayCompositor")
        chrome_options.add_argument("--log-level=3")
        chrome_options.add_argument(f"user-agent={self.user_agents.random}")
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation", "enable-logging"])
        chrome_options.add_experimental_option("useAutomationExtension", False)
        try:
            driver = webdriver.Chrome(
                service=Service(ChromeDriverManager().install()),
                options=chrome_options
            )
            driver.set_page_load_timeout(30)
        except Exception as e:
            logging.error(f"Error initializing ChromeDriver: {e}")
            raise e
        self.driver_pool.append(driver)
        return driver

    async def smart_fetch(self, url, retries=3):
        if url in self.cache:
            if (time.time() - self.cache_timestamp[url]) < self.cache_ttl:
                return self.cache[url]
            else:
                del self.cache[url]
                del self.cache_timestamp[url]

        async with self.semaphore:
            for _ in range(retries):
                proxy = random.choice(self.proxies) if self.proxies else None
                try:
                    async with self.requests_session.get(
                        url,
                        proxy=f'http://{proxy}' if proxy else None,
                        timeout=20,
                        ssl=self.ssl_context
                    ) as response:
                        if response.status == 200:
                            text = await response.text()
                            self.cache[url] = text
                            self.cache_timestamp[url] = time.time()
                            return text
                except Exception as e:
                    logging.debug(f"Error fetching {url} via proxy {proxy}: {e}")
                    if proxy and proxy in self.proxies:
                        self.proxies.remove(proxy)
                    continue
        return None

    def smart_parse(self, result, selectors):
        parsed = {}
        for key in ['title', 'link', 'desc']:
            value = None
            sel = selectors.get(key)
            if sel:
                sel_list = [sel] if isinstance(sel, str) else sel
                for s in sel_list:
                    try:
                        elem = result.select_one(s)
                        if elem:
                            if key == 'link':
                                value = elem.get('href', '').strip()
                            else:
                                value = elem.get_text(strip=True)
                            if value:
                                break
                    except Exception:
                        continue
            parsed[key] = value or ""
        return parsed

    # ------------------- وظائف البحث الرئيسية -------------------
    async def search_engine(self, engine, query):
        if engine == 'google':
            return await self.playwright_google_search(query)
        config = self.Config.SEARCH_ENGINES[engine]
        search_url = f"{config['url']}{quote(query)}"
        try:
            html = await self.smart_fetch(search_url)
            if not html:
                return []
            soup = BeautifulSoup(html, 'html.parser')
            results = []
            for result in soup.select(config['selectors']['results']):
                try:
                    selectors = {
                        'title': config['selectors'].get('title'),
                        'link': config['selectors'].get('link'),
                        'desc': config['selectors'].get('desc')
                    }
                    parsed = self.smart_parse(result, selectors)
                    if parsed['title'] and parsed['link']:
                        link = parsed['link']
                        if link and not link.startswith('http'):
                            parsed_url = urlparse(search_url)
                            link = f"{parsed_url.scheme}://{parsed_url.netloc}{link}"
                        parsed['link'] = link
                        results.append(parsed)
                    else:
                        continue
                except Exception as e:
                    logging.warning(f"Error parsing result from {engine}: {e}")
                    continue
            return results[:10]
        except Exception as e:
            logging.error(f"Error in search {engine}: {e}")
            return []

    async def playwright_google_search(self, query):
        results = []
        url = f"https://www.google.com/search?q={quote(query)}"
        try:
            async with async_playwright() as p:
                browser = await p.chromium.launch(headless=True)
                context = await browser.new_context()
                page = await context.new_page()
                await page.goto(url, timeout=PLAYWRIGHT_TIMEOUT)
                await page.wait_for_selector("div.g", timeout=PLAYWRIGHT_TIMEOUT)
                for _ in range(3):
                    await page.evaluate("window.scrollBy(0, 800)")
                    await asyncio.sleep(1)
                html = await page.content()
                soup = BeautifulSoup(html, 'html.parser')
                for g in soup.select("div.g"):
                    title_elm = g.select_one("h3")
                    link_elm = g.select_one("a[href]")
                    desc_elm = g.select_one("div.VwiC3b")
                    if title_elm and link_elm:
                        title = title_elm.get_text(strip=True)
                        link = link_elm['href']
                        desc = desc_elm.get_text(strip=True) if desc_elm else ""
                        results.append({
                            "title": title,
                            "link": link,
                            "desc": desc
                        })
                await browser.close()
            return results[:10]
        except Exception as e:
            logging.error(f"Error in playwright_google_search: {e}\nPlease run 'playwright install' to download browsers.")
            return []

    async def playwright_search(self, platform, query):
        from playwright.async_api import async_playwright
        base_url = self.Config.SOCIAL_MEDIA[platform]
        url = f"{base_url}{quote(query)}"
        results = []
        try:
            async with async_playwright() as p:
                browser = await p.chromium.launch(headless=True)
                context = await browser.new_context()
                page = await context.new_page()
                await page.goto(url, timeout=PLAYWRIGHT_TIMEOUT)
                if platform.lower() == "tiktok":
                    await page.wait_for_selector("div.tiktok-1q5vbm-DivItemContainer", timeout=PLAYWRIGHT_TIMEOUT)
                else:
                    await page.wait_for_selector("div[role='main']", timeout=PLAYWRIGHT_TIMEOUT)
                last_height = await page.evaluate("document.body.scrollHeight")
                for _ in range(6):
                    await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                    await asyncio.sleep(3)
                    new_height = await page.evaluate("document.body.scrollHeight")
                    if new_height == last_height:
                        break
                    last_height = new_height
                content = await page.content()
                soup = BeautifulSoup(content, 'html.parser')
                results = self.parse_social_content(platform, soup)
                await browser.close()
            return results[:20]
        except Exception as e:
            logging.error(f"Error in playwright search {platform}: {e}\nPlease run 'playwright install' to download browsers.")
            return []

    def parse_social_content(self, platform, soup):
        if platform.lower() == 'facebook':
            return self.parse_facebook(soup)
        elif platform.lower() == 'instagram':
            return self.parse_instagram(soup)
        elif platform.lower() == 'twitter':
            return self.parse_twitter(soup)
        elif platform.lower() == 'linkedin':
            return self.parse_linkedin(soup)
        elif platform.lower() == 'reddit':
            return self.parse_reddit(soup)
        elif platform.lower() == 'tiktok':
            return self.parse_tiktok(soup)
        elif platform.lower() == 'pinterest':
            return self.parse_pinterest(soup)
        else:
            return [{'content': soup.get_text(strip=True)}]

    def parse_facebook(self, soup):
        results = []
        for profile in soup.select("div.x1yztbdb, div._5aj7"):
            name_elem = profile.select_one("a")
            if name_elem and 'href' in name_elem.attrs:
                results.append({
                    'name': name_elem.get_text(strip=True),
                    'url': name_elem['href']
                })
        return results

    def parse_instagram(self, soup):
        results = []
        for script in soup.find_all('script', type='application/ld+json'):
            try:
                data = json.loads(script.string)
                if isinstance(data, list):
                    for item in data:
                        if isinstance(item, dict) and 'url' in item:
                            results.append(item)
                elif isinstance(data, dict) and 'url' in data:
                    results.append(data)
            except Exception as e:
                logging.debug(f"Instagram parsing error: {e}")
                continue
        return results

    def parse_twitter(self, soup):
        results = []
        for tweet in soup.select("div[data-testid='tweet']"):
            text = tweet.get_text(strip=True)
            results.append({'tweet': text})
        return results

    def parse_linkedin(self, soup):
        results = []
        for profile in soup.select("div.search-result__info"):
            name = profile.get_text(strip=True)
            results.append({'profile': name})
        return results

    def parse_reddit(self, soup):
        results = []
        for post in soup.select("div.SearchResults__results div.Post"):
            title_elem = post.select_one("h3")
            if title_elem:
                title = title_elem.get_text(strip=True)
                results.append({'title': title})
        return results

    def parse_tiktok(self, soup):
        results = []
        for item in soup.select("div.tiktok-1q5vbm-DivItemContainer"):
            text = item.get_text(strip=True)
            if text:
                results.append({'content': text})
        if not results:
            for div in soup.find_all("div"):
                text = div.get_text(strip=True)
                if text and len(text) > 20:
                    results.append({'content': text})
        return results

    def parse_pinterest(self, soup):
        results = []
        for img in soup.find_all("img"):
            alt = img.get("alt", "").strip()
            if alt:
                results.append({'description': alt})
        return results

    async def search_data_source(self, source, query):
        config = self.Config.DATA_SOURCES[source]
        search_url = f"{config['url']}{quote(query)}"
        try:
            html = await self.smart_fetch(search_url)
            if not html:
                return []
            soup = BeautifulSoup(html, 'html.parser')
            results = []
            for result in soup.select(config['selectors']['results']):
                try:
                    selectors = {
                        'title': config['selectors'].get('title'),
                        'link': config['selectors'].get('link'),
                        'desc': config['selectors'].get('desc')
                    }
                    parsed = self.smart_parse(result, selectors)
                    if parsed['title'] and parsed['link']:
                        link = parsed['link']
                        if link and not link.startswith('http'):
                            parsed_url = urlparse(search_url)
                            link = f"{parsed_url.scheme}://{parsed_url.netloc}{link}"
                        parsed['link'] = link
                        results.append(parsed)
                    else:
                        continue
                except Exception as e:
                    logging.warning(f"Error parsing data source result from {source}: {e}")
                    continue
            return results[:10]
        except Exception as e:
            logging.error(f"Error in data source search {source}: {e}")
            return []

    async def search_images(self, query):
        url = f"https://www.google.com/search?tbm=isch&q={quote(query)}"
        image_urls = []
        try:
            async with async_playwright() as p:
                browser = await p.chromium.launch(headless=True)
                context = await browser.new_context()
                page = await context.new_page()
                await page.goto(url, timeout=PLAYWRIGHT_TIMEOUT)
                await page.wait_for_selector("img", timeout=PLAYWRIGHT_TIMEOUT)
                for _ in range(3):
                    await page.evaluate("window.scrollBy(0, 1000)")
                    await asyncio.sleep(1)
                content = await page.content()
                soup = BeautifulSoup(content, 'html.parser')
                for img in soup.find_all("img"):
                    src = img.get("src") or img.get("data-src")
                    if src and src.startswith("http"):
                        image_urls.append(src)
                await browser.close()
            return image_urls[:20]
        except Exception as e:
            logging.error(f"Error in image search: {e}\nPlease run 'playwright install' to download browsers.")
            return []

    async def google_custom_search(self, query):
        return await asyncio.to_thread(self._google_custom_search, query)

    def _google_custom_search(self, query):
        url = f"https://www.googleapis.com/customsearch/v1?key={GOOGLE_API_KEY}&cx={GOOGLE_CX}&q={quote(query)}"
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                items = data.get("items", [])
                results = []
                for item in items:
                    results.append({
                        "title": item.get("title", ""),
                        "link": item.get("link", ""),
                        "snippet": item.get("snippet", "")
                    })
                return results
            else:
                logging.error(f"Google Custom Search API error: {response.status_code} {response.text}")
                return []
        except Exception as e:
            logging.error(f"Error in google_custom_search: {e}")
            return []

    async def search_shodan(self, query):
        return await asyncio.to_thread(self._search_shodan, query)

    def _search_shodan(self, query):
        url = f"https://api.shodan.io/shodan/host/search?key={SHODAN_API_KEY}&query={quote(query)}"
        try:
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                results = data.get("matches", [])
                formatted = []
                for item in results:
                    formatted.append({
                        "ip_str": item.get("ip_str", ""),
                        "port": item.get("port", ""),
                        "hostnames": item.get("hostnames", []),
                        "org": item.get("org", ""),
                        "location": item.get("location", {})
                    })
                return formatted
            else:
                logging.error(f"Shodan API error: {response.status_code} {response.text}")
                return []
        except Exception as e:
            logging.error(f"Error in search_shodan: {e}")
            return []

    # الدوال الجديدة لمصادر البحث الإضافية:
    async def search_censys(self, query):
        key = self.Config.API_KEYS.get("CENSYS")
        if not key:
            logging.error("Censys API key not set.")
            return []
        url = f"https://censys.io/api/v1/search/ipv4?query={quote(query)}"
        headers = {"Accept": "application/json", "Authorization": f"Basic {key}"}
        try:
            response = await asyncio.to_thread(requests.get, url, headers=headers, timeout=10)
            if response.status_code == 200:
                data = response.json()
                results = data.get("results", [])
                return results
            else:
                logging.error(f"Censys API error: {response.status_code} {response.text}")
                return []
        except Exception as e:
            logging.error(f"Error in search_censys: {e}")
            return []

    async def search_fofa(self, query):
        email = self.Config.API_KEYS.get("FOFA", {}).get("email", "")
        key = self.Config.API_KEYS.get("FOFA", {}).get("key", "")
        if not email or not key:
            logging.error("FOFA API credentials not set.")
            return []
        encoded_query = base64.b64encode(query.encode()).decode()
        url = f"https://fofa.info/api/v1/search/all?email={email}&key={key}&qbase64={encoded_query}&size=100"
        try:
            response = await asyncio.to_thread(requests.get, url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                results = data.get("results", [])
                return results
            else:
                logging.error(f"FOFA API error: {response.status_code} {response.text}")
                return []
        except Exception as e:
            logging.error(f"Error in search_fofa: {e}")
            return []

    async def search_intelligencex(self, query):
        key = self.Config.API_KEYS.get("INTELLIGENCEX")
        if not key:
            logging.error("IntelligenceX API key not set.")
            return []
        url = f"https://api.intelligencex.com/v1/search?q={quote(query)}"
        headers = {"Authorization": f"Bearer {key}"}
        try:
            response = await asyncio.to_thread(requests.get, url, headers=headers, timeout=10)
            if response.status_code == 200:
                data = response.json()
                results = data.get("results", [])
                return results
            else:
                logging.error(f"IntelligenceX API error: {response.status_code} {response.text}")
                return []
        except Exception as e:
            logging.error(f"Error in search_intelligencex: {e}")
            return []

    async def search_all_sources(self, query):
        tasks = [
            self.search_engine("google", query),
            self.playwright_search("twitter", query),
            self.search_dark_web_deep(query),
            self.search_leaks_pastebin(query),
            self.search_leaks_dehashed(query),
            self.search_leaks_hibp(query) if "@" in query else asyncio.sleep(0, result=[]),
            self.search_leaks_leaklooker(query),
            self.search_social_leaks(query),
            self.search_censys(query),
            self.search_fofa(query),
            self.search_intelligencex(query)
        ]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        merged = {}
        source_names = ["google", "twitter", "dark_web", "pastebin", "dehashed", "hibp", "leaklooker", "socialleaks",
                        "censys", "fofa", "intelligencex"]
        for name, res in zip(source_names, results):
            if isinstance(res, Exception):
                logging.error(f"Error in {name}: {res}")
                merged[name] = []
            else:
                merged[name] = res
        return merged

    async def search_dark_web_deep(self, query):
        tasks = [
            self.search_dark_web_torch(query),
            self.search_dark_web_notevil(query),
            self.search_dark_web_ahmia(query),
            self.search_dark_web_darksearch(query)
        ]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        merged = []
        for res in results:
            if isinstance(res, Exception):
                logging.error(f"Error in dark web deep search: {res}")
            else:
                merged.extend(res)
        return merged

    # باقي الدوال (للبحث العميق في Dark Web، تسريبات، Social Leaks) تبقى كما هي.
    async def search_dark_web_torch(self, query):
        from aiohttp_socks import ProxyConnector
        connector = ProxyConnector.from_url('socks5://127.0.0.1:9050')
        url = f"http://xmh57jrzrnw6insl.onion/search?q={quote(query)}"
        try:
            async with aiohttp.ClientSession(connector=connector) as session:
                async with session.get(url, timeout=90) as resp:
                    if resp.status == 200:
                        html = await resp.text()
                        soup = BeautifulSoup(html, 'html.parser')
                        results = []
                        for item in soup.select("div.result"):
                            title = item.select_one("h3").get_text(strip=True) if item.select_one("h3") else ""
                            link = item.select_one("a")["href"] if item.select_one("a") else ""
                            snippet = item.select_one("p").get_text(strip=True) if item.select_one("p") else ""
                            results.append({
                                "title": title,
                                "link": link,
                                "snippet": snippet
                            })
                        return results
                    else:
                        logging.error(f"Torch search returned status: {resp.status}")
                        return []
        except Exception as e:
            logging.error(f"Error in search_dark_web_torch: {e}")
            return []

    async def search_dark_web_notevil(self, query):
        from aiohttp_socks import ProxyConnector
        connector = ProxyConnector.from_url('socks5://127.0.0.1:9050')
        url = f"http://9g2ag6f3h6znpfqf.onion/search?q={quote(query)}"
        try:
            async with aiohttp.ClientSession(connector=connector) as session:
                async with session.get(url, timeout=90) as resp:
                    if resp.status == 200:
                        html = await resp.text()
                        soup = BeautifulSoup(html, 'html.parser')
                        results = []
                        for item in soup.select("div.result"):
                            title = item.select_one("h3").get_text(strip=True) if item.select_one("h3") else ""
                            link = item.select_one("a")["href"] if item.select_one("a") else ""
                            snippet = item.select_one("p").get_text(strip=True) if item.select_one("p") else ""
                            results.append({
                                "title": title,
                                "link": link,
                                "snippet": snippet
                            })
                        return results
                    else:
                        logging.error(f"Not Evil search returned status: {resp.status}")
                        return []
        except Exception as e:
            logging.error(f"Error in search_dark_web_notevil: {e}")
            return []

    async def search_dark_web_ahmia(self, query):
        url = f"https://ahmia.fi/search/?q={quote(query)}"
        try:
            html = await self.smart_fetch(url)
            if not html:
                return []
            soup = BeautifulSoup(html, 'html.parser')
            results = []
            for item in soup.select("div.search-result"):
                title = item.select_one("h3").get_text(strip=True) if item.select_one("h3") else ""
                link = item.select_one("a")["href"] if item.select_one("a") else ""
                snippet = item.select_one("p").get_text(strip=True) if item.select_one("p") else ""
                results.append({
                    "title": title,
                    "link": link,
                    "snippet": snippet
                })
            return results
        except Exception as e:
            logging.error(f"Error in search_dark_web_ahmia: {e}")
            return []

    async def search_dark_web_darksearch(self, query):
        url = f"https://darksearch.io/search?q={quote(query)}"
        try:
            html = await self.smart_fetch(url)
            if not html:
                return []
            soup = BeautifulSoup(html, 'html.parser')
            results = []
            for item in soup.select("div.result"):
                title = item.select_one("h3").get_text(strip=True) if item.select_one("h3") else ""
                link = item.select_one("a")["href"] if item.select_one("a") else ""
                snippet = item.select_one("p").get_text(strip=True) if item.select_one("p") else ""
                results.append({
                    "title": title,
                    "link": link,
                    "snippet": snippet
                })
            return results
        except Exception as e:
            logging.error(f"Error in search_dark_web_darksearch: {e}")
            return []

    async def search_leaks_pastebin(self, query):
        url = f"https://pastebin.com/search?q={quote(query)}"
        try:
            html = await self.smart_fetch(url)
            if not html:
                return []
            soup = BeautifulSoup(html, 'html.parser')
            results = []
            for item in soup.select("div.maintable a"):
                title = item.get_text(strip=True)
                link = item.get("href")
                if link and not link.startswith("http"):
                    link = "https://pastebin.com" + link
                results.append({
                    "title": title,
                    "link": link
                })
            return results[:10]
        except Exception as e:
            logging.error(f"Error in search_leaks_pastebin: {e}")
            return []

    async def search_leaks_dehashed(self, query):
        url = f"https://api.dehashed.com/search?query={quote(query)}"
        try:
            response = await asyncio.to_thread(requests.get, url, auth=("username", DEHASHED_API_KEY), timeout=10)
            if response.status_code == 200:
                data = response.json()
                results = data.get("entries", [])
                return results
            else:
                logging.error(f"Dehashed API error: {response.status_code} {response.text}")
                return []
        except Exception as e:
            logging.error(f"Error in search_leaks_dehashed: {e}")
            return []

    async def search_leaks_hibp(self, email):
        url = f"https://haveibeenpwned.com/api/v3/breachedaccount/{quote(email)}"
        headers = {
            "hibp-api-key": HIBP_API_KEY,
            "User-Agent": "CyberSearchEngine"
        }
        try:
            response = await asyncio.to_thread(requests.get, url, headers=headers, timeout=10)
            if response.status_code == 200:
                return response.json()
            else:
                logging.error(f"HIBP API error: {response.status_code} {response.text}")
                return []
        except Exception as e:
            logging.error(f"Error in search_leaks_hibp: {e}")
            return []

    async def search_leaks_leaklooker(self, query):
        url = f"https://leaklooker.example.com/api/search?q={quote(query)}"
        try:
            html = await self.smart_fetch(url)
            if not html:
                return []
            data = json.loads(html)
            return data.get("results", [])
        except Exception as e:
            logging.error(f"Error in search_leaks_leaklooker: {e}")
            return []

    async def search_social_leaks(self, query):
        url = f"https://socialleaks.example.com/api/search?q={quote(query)}"
        try:
            html = await self.smart_fetch(url)
            if not html:
                return []
            data = json.loads(html)
            return data.get("results", [])
        except Exception as e:
            logging.error(f"Error in search_social_leaks: {e}")
            return []
