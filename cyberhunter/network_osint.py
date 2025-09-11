# network_osint.py
import os
import subprocess
import json
import logging

def check_tool(path, tool_name):
    """
    تتحقق من وجود ملف أو مجلد الأداة في المسار المحدد.
    """
    if os.path.exists(path):
        logging.info(f"{tool_name} موجود بنجاح في المسار: {path}")
        return True
    else:
        logging.error(f"{tool_name} غير موجود في المسار: {path}")
        return False

def run_theharvester(target):
    """
    يستدعي theHarvester عبر سطر الأوامر للبحث عن معلومات حول الهدف.
    يتم التحقق من توافر الأداة أولاً.
    """
    tool_path = os.path.join("theHarvester", "theHarvester.py")
    if not check_tool(tool_path, "theHarvester"):
        return "لم يتم العثور على theHarvester."
    try:
        cmd = ["python", tool_path, "-d", target, "-b", "all", "-f", "theharvester_output.txt"]
        logging.info("تشغيل theHarvester...")
        subprocess.run(cmd, check=True)
        with open("theharvester_output.txt", "r", encoding="utf-8") as f:
            output = f.read()
        if output.strip():
            logging.info("تم الحصول على نتائج theHarvester.")
            return output
        else:
            logging.warning("تم تشغيل theHarvester لكن لم يتم الحصول على نتائج.")
            return "لم يتم الحصول على نتائج theHarvester."
    except Exception as e:
        logging.error(f"خطأ أثناء تشغيل theHarvester: {e}")
        return "لم يتم الحصول على نتائج theHarvester."

def run_recon_ng(target):
    """
    يستدعي Recon-ng عبر سطر الأوامر باستخدام سكريبت بسيط.
    يتم التحقق من توافر أداة Recon-ng.
    """
    tool_path = os.path.join("recon-ng", "recon-ng.py")
    if not check_tool(tool_path, "Recon-ng"):
        return "لم يتم العثور على Recon-ng."
    try:
        script = f"workspace create default; add domains {target}; show domains; exit"
        cmd = ["python", tool_path, "-x", script]
        logging.info("تشغيل Recon-ng...")
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        if result.stdout.strip():
            logging.info("تم الحصول على نتائج Recon-ng.")
            return result.stdout
        else:
            logging.warning("تم تشغيل Recon-ng لكن لم يتم الحصول على نتائج.")
            return "لم يتم الحصول على نتائج Recon-ng."
    except Exception as e:
        logging.error(f"خطأ أثناء تشغيل Recon-ng: {e}")
        return "لم يتم الحصول على نتائج Recon-ng."

def run_spiderfoot(target):
    """
    يستدعي SpiderFoot عبر سطر الأوامر لتوليد تقرير حول الهدف.
    يتم التحقق من توافر SpiderFoot.
    """
    tool_path = os.path.join("spiderfoot", "spiderfoot.py")
    if not check_tool(tool_path, "SpiderFoot"):
        return "لم يتم العثور على SpiderFoot."
    try:
        cmd = ["python", tool_path, "-s", target, "-o", "json", "--quiet"]
        logging.info("تشغيل SpiderFoot...")
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        if result.stdout.strip():
            logging.info("تم الحصول على نتائج SpiderFoot.")
            return result.stdout
        else:
            logging.warning("تم تشغيل SpiderFoot لكن لم يتم الحصول على نتائج.")
            return "لم يتم الحصول على نتائج SpiderFoot."
    except Exception as e:
        logging.error(f"خطأ أثناء تشغيل SpiderFoot: {e}")
        return "لم يتم الحصول على نتائج SpiderFoot."

def run_all_network_osint(target):
    """
    يجمع نتائج البحث من الأدوات الثلاثة: theHarvester، Recon-ng، SpiderFoot.
    يُرجع قاموسًا يحتوي على نتائج كل أداة.
    """
    results = {}
    results["theHarvester"] = run_theharvester(target)
    results["Recon-ng"] = run_recon_ng(target)
    results["SpiderFoot"] = run_spiderfoot(target)
    return results

# اختبار الدوال بشكل مستقل (يمكن حذف هذا الجزء عند دمج الملف مع النظام)
if __name__ == "__main__":
    target = input("أدخل اسم الهدف للبحث: ")
    res = run_all_network_osint(target)
    print(json.dumps(res, ensure_ascii=False, indent=2))
