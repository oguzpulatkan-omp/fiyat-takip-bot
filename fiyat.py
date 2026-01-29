import requests
BOT_TOKEN = "8536856633:AAFNK2QH94b1pIv1t_b-G1sPw0fZWxmBY4U"
CHAT_ID = "5796701752"

def telegram_mesaj_gonder(mesaj):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    data = {
        "chat_id": CHAT_ID,
        "text": mesaj
    }
    requests.post(url, data=data)
from playwright.sync_api import sync_playwright
from datetime import datetime
import csv
import os

url = "https://www.n11.com/urun/kiwi-kcc-4323-hali-ve-koltuk-yikama-makinesi-48756391?magaza=n11"
csv_file = "fiyatlar.csv"

def fiyat_sayiya_cevir(text):
    # "3.999,00 TL" → 3999
    return int(text.replace(".", "").replace(",", "").split()[0])

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto(url, timeout=60000)

    page.wait_for_selector("ins", timeout=20000)
    price_text = page.locator("ins").first.inner_text()
    price = fiyat_sayiya_cevir(price_text)

    browser.close()

tarih = datetime.now().strftime("%Y-%m-%d %H:%M")

# Eski fiyat var mı?
onceki_fiyat = None
if os.path.exists(csv_file):
    with open(csv_file, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
        if len(rows) > 1:
            onceki_fiyat = int(rows[-1][1])

# CSV'ye yaz
dosya_yeni = not os.path.exists(csv_file)
with open(csv_file, "a", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    if dosya_yeni:
        writer.writerow(["Tarih", "Fiyat"])
    writer.writerow([tarih, price])

print("📌 Güncel fiyat:", price, "TL")

if onceki_fiyat:
    if price < onceki_fiyat:
        print("🔥 FİYAT DÜŞTÜ!")
        print("Önceki:", onceki_fiyat, "TL")
    else:
        print("⬆️ Fiyat düşmedi")
input