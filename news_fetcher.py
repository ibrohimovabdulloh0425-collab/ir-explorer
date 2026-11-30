"""
news_fetcher.py
================
Kun.uz'dan yangiliklarni olib, to'liq matn va rasm bilan boyitib,
news_analysis.json fayliga saqlaydigan qayta ishlatiladigan modul.

Bu mantiq ilgari faqat app.py (terminal skripti) ichida edi. Endi u
shu yerga ko'chirildi, shunda:
  - app.py hali ham terminaldan qo'lda ishga tushirilishi mumkin
    (masalan avtomatlashtirilgan GitHub Action orqali),
  - main.py (FastAPI) esa xuddi shu mantiqni frontend'dagi
    "🔄 Yangilash" tugmasi bosilganda chaqira oladi,
va ikkala joyda kod takrorlanmaydi.
"""

from __future__ import annotations

import json
import os
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

import feedparser
import requests
from bs4 import BeautifulSoup

RSS_URL = "https://kun.uz/news/rss"
MAX_NEWS_COUNT = 5
HTTP_TIMEOUT = 10
HEADERS = {"User-Agent": "Mozilla/5.0 (IR-Explorer news fetcher)"}

KEYWORDS = [
    # Iqtisodiyot
    "iqtisod", "iqtisodiyot", "moliya", "bank", "valyuta", "kurs",
    "byudjet", "soliq", "inflyatsiya", "investitsiya", "investor",
    "eksport", "import", "savdo", "narx", "narxlar", "bozor",
    "YIM", "YaIM", "kredit", "qarz", "energetika", "neft", "gaz",
    # Biznes
    "biznes", "tadbirkorlik", "tadbirkor", "kompaniya", "startap",
    "loyiha", "ishlab chiqarish", "eksportchi", "sanoat", "korxona",
    # Siyosat
    "siyosat", "prezident", "hukumat", "vazirlik", "vazir",
    "parlament", "senat", "qonun", "farmon", "qaror",
    "diplomatiya", "xalqaro", "tashqi siyosat", "vashington",
    "moskva", "pekin", "brussel", "sammit", "muzokara",
]


def _select_news(feed) -> list:
    selected = []
    for entry in feed.entries:
        text_to_check = entry.title.lower()
        if hasattr(entry, "summary"):
            text_to_check += " " + entry.summary.lower()

        if any(kw in text_to_check for kw in KEYWORDS):
            selected.append(entry)

        if len(selected) >= MAX_NEWS_COUNT:
            break

    if not selected:
        selected = feed.entries[:MAX_NEWS_COUNT]

    return selected


def _get_full_article(url: str) -> tuple[str | None, str | None]:
    """Havoladagi sahifadan to'liq maqola matnini va rasmini ajratib oladi."""
    try:
        page = requests.get(url, headers=HEADERS, timeout=HTTP_TIMEOUT)
        soup = BeautifulSoup(page.content, "html.parser")

        paragraphs = soup.find_all("p")
        article_text = "\n\n".join(
            p.get_text(strip=True) for p in paragraphs if p.get_text(strip=True)
        )

        image_url = None
        og_image = soup.find("meta", property="og:image")
        if og_image and og_image.get("content"):
            image_url = og_image["content"]

        return (article_text if article_text else None), image_url
    except Exception:
        return None, None


def _fetch_feed():
    """RSS ni timeout bilan yuklaydi (feedparser.parse(url) timeout bermaydi)."""
    resp = requests.get(RSS_URL, headers=HEADERS, timeout=HTTP_TIMEOUT)
    resp.raise_for_status()
    feed = feedparser.parse(resp.content)
    if not feed.entries:
        raise RuntimeError("Kun.uz RSS bo'sh qaytdi")
    return feed


def fetch_and_save_news(save_path: str | Path = "news_analysis.json") -> dict:
    """
    Kun.uz'dan eng so'nggi mos yangiliklarni oladi, har birining to'liq
    matnini va rasmini parallel yig'adi, natijani JSON faylga atomik
    yozadi va xuddi shu natijani (dict) qaytaradi.

    RSS yuklanmasa istisno ko'tariladi (eski fayl buzilmaydi).
    """
    feed = _fetch_feed()
    selected_news = _select_news(feed)

    with ThreadPoolExecutor(max_workers=len(selected_news) or 1) as pool:
        articles = list(pool.map(lambda n: _get_full_article(n.link), selected_news))

    results = []
    for news, (full_text, image_url) in zip(selected_news, articles):
        if not full_text:
            full_text = news.summary if hasattr(news, "summary") else "Matn topilmadi."
        results.append(
            {
                "title": news.title,
                "link": news.link,
                "published": news.published if hasattr(news, "published") else None,
                "image": image_url,
                "text": full_text,
            }
        )

    output_data = {
        # UTC (ISO 8601): Render serveri va lokal kompyuter vaqt zonalari
        # farq qilsa ham "eskirganlik" to'g'ri hisoblanadi.
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "results": results,
    }

    path = Path(save_path)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(output_data, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tmp, path)  # atomik: o'qiyotgan so'rov yarim fayl ko'rmaydi

    return output_data
