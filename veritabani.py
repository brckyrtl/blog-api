"""SQLite bağlantısı ve tablo kurulumu."""
import os
import sqlite3
from pathlib import Path

VARSAYILAN = Path(__file__).with_name("blog.db")


def baglan():
    """Her istek için yeni bir bağlantı açar, iş bitince kapatır."""
    dosya = os.getenv("BLOG_DB", VARSAYILAN)
    baglanti = sqlite3.connect(dosya, check_same_thread=False)
    baglanti.row_factory = sqlite3.Row
    try:
        baglanti.execute(
            """
            CREATE TABLE IF NOT EXISTS yazilar (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                baslik TEXT NOT NULL,
                icerik TEXT NOT NULL,
                yazar TEXT NOT NULL,
                olusturma TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        yield baglanti
    finally:
        baglanti.close()
