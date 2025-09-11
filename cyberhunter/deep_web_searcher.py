# deep_web_searcher.py
import asyncio
import logging
import json
from urllib.parse import quote
import aiohttp
from aiohttp_socks import ProxyConnector
from bs4 import BeautifulSoup

class DeepWebSearcher:
    """
    كلاس للبحث العميق في الدارك ويب باستخدام عدة محركات بحث:
      - Torch
      - Not Evil
      - Ahmia
      - DarkSearch

    يستخدم Tor (منفذ 9050) لتوجيه الطلبات عبر ProxyConnector.
    """
    
    @staticmethod
    async def search_dark_web_torch(query):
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
                            desc = item.select_one("p").get_text(strip=True) if item.select_one("p") else ""
                            results.append({
                                "title": title,
                                "url": link,
                                "desc": desc,
                                "reliability": "متوسط"
                            })
                        return results
                    else:
                        logging.error(f"Torch search returned status: {resp.status}")
                        return []
        except Exception as e:
            logging.error(f"Error in search_dark_web_torch: {e}")
            return []

    @staticmethod
    async def search_dark_web_notevil(query):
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
                            desc = item.select_one("p").get_text(strip=True) if item.select_one("p") else ""
                            results.append({
                                "title": title,
                                "url": link,
                                "desc": desc,
                                "reliability": "متوسط"
                            })
                        return results
                    else:
                        logging.error(f"Not Evil search returned status: {resp.status}")
                        return []
        except Exception as e:
            logging.error(f"Error in search_dark_web_notevil: {e}")
            return []

    @staticmethod
    async def search_dark_web_ahmia(query):
        url = f"https://ahmia.fi/search/?q={quote(query)}"
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, timeout=90) as resp:
                    if resp.status == 200:
                        html = await resp.text()
                        soup = BeautifulSoup(html, 'html.parser')
                        results = []
                        for item in soup.select("div.search-result"):
                            title = item.select_one("h3").get_text(strip=True) if item.select_one("h3") else ""
                            link = item.select_one("a")["href"] if item.select_one("a") else ""
                            desc = item.select_one("p").get_text(strip=True) if item.select_one("p") else ""
                            results.append({
                                "title": title,
                                "url": link,
                                "desc": desc,
                                "reliability": "متوسط"
                            })
                        return results
                    else:
                        logging.error(f"Ahmia search returned status: {resp.status}")
                        return []
        except Exception as e:
            logging.error(f"Error in search_dark_web_ahmia: {e}")
            return []

    @staticmethod
    async def search_dark_web_darksearch(query):
        url = f"https://darksearch.io/search?q={quote(query)}"
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, timeout=90) as resp:
                    if resp.status == 200:
                        html = await resp.text()
                        soup = BeautifulSoup(html, 'html.parser')
                        results = []
                        for item in soup.select("div.result"):
                            title = item.select_one("h3").get_text(strip=True) if item.select_one("h3") else ""
                            link = item.select_one("a")["href"] if item.select_one("a") else ""
                            desc = item.select_one("p").get_text(strip=True) if item.select_one("p") else ""
                            results.append({
                                "title": title,
                                "url": link,
                                "desc": desc,
                                "reliability": "متوسط"
                            })
                        return results
                    else:
                        logging.error(f"DarkSearch returned status: {resp.status}")
                        return []
        except Exception as e:
            logging.error(f"Error in search_dark_web_darksearch: {e}")
            return []

    @staticmethod
    async def search_all_deep_web(query):
        """
        يجمع نتائج البحث من جميع محركات الدارك ويب المذكورة.
        """
        tasks = [
            DeepWebSearcher.search_dark_web_torch(query),
            DeepWebSearcher.search_dark_web_notevil(query),
            DeepWebSearcher.search_dark_web_ahmia(query),
            DeepWebSearcher.search_dark_web_darksearch(query)
        ]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        merged = []
        for res in results:
            if isinstance(res, Exception):
                logging.error(f"Error in deep web search: {res}")
            else:
                merged.extend(res)
        return merged

    @staticmethod
    async def search_dark_web(query):
        """
        طريقة بديلة تُعيد نتائج البحث العميق من الدارك ويب من خلال استدعاء search_all_deep_web.
        """
        return await DeepWebSearcher.search_all_deep_web(query)

