"""Blog REST API."""
import sqlite3
from typing import List

from fastapi import Depends, FastAPI, HTTPException, Path, Query, Response

from modeller import Yazi, YaziGirdi
from veritabani import baglan

app = FastAPI(title="Blog API", version="1.0.0")

# Geçerli kimlik: 1 ile SQLite'ın en büyük tam sayısı arası
KIMLIK = Path(ge=1, le=2**63 - 1)


def yazi_bul(db: sqlite3.Connection, yazi_id: int) -> dict:
    satir = db.execute(
        "SELECT * FROM yazilar WHERE id = ?", (yazi_id,)
    ).fetchone()
    if satir is None:
        raise HTTPException(status_code=404, detail="Yazı bulunamadı")
    return dict(satir)


@app.get("/yazilar", response_model=List[Yazi])
def listele(
    limit: int = Query(10, ge=1, le=100),
    atla: int = Query(0, ge=0, le=1_000_000),
    db: sqlite3.Connection = Depends(baglan),
):
    satirlar = db.execute(
        "SELECT * FROM yazilar ORDER BY id DESC LIMIT ? OFFSET ?",
        (limit, atla),
    ).fetchall()
    return [dict(s) for s in satirlar]


@app.get("/yazilar/{yazi_id}", response_model=Yazi)
def getir(yazi_id: int = KIMLIK, db: sqlite3.Connection = Depends(baglan)):
    return yazi_bul(db, yazi_id)


@app.post("/yazilar", response_model=Yazi, status_code=201)
def olustur(yazi: YaziGirdi, db: sqlite3.Connection = Depends(baglan)):
    with db:
        imlec = db.execute(
            "INSERT INTO yazilar (baslik, icerik, yazar) VALUES (?, ?, ?)",
            (yazi.baslik, yazi.icerik, yazi.yazar),
        )
    return yazi_bul(db, imlec.lastrowid)


@app.put("/yazilar/{yazi_id}", response_model=Yazi)
def guncelle(
    yazi: YaziGirdi,
    yazi_id: int = KIMLIK,
    db: sqlite3.Connection = Depends(baglan),
):
    yazi_bul(db, yazi_id)
    with db:
        db.execute(
            "UPDATE yazilar SET baslik = ?, icerik = ?, yazar = ? WHERE id = ?",
            (yazi.baslik, yazi.icerik, yazi.yazar, yazi_id),
        )
    return yazi_bul(db, yazi_id)


@app.delete("/yazilar/{yazi_id}", status_code=204)
def sil(yazi_id: int = KIMLIK, db: sqlite3.Connection = Depends(baglan)):
    yazi_bul(db, yazi_id)
    with db:
        db.execute("DELETE FROM yazilar WHERE id = ?", (yazi_id,))
    return Response(status_code=204)
