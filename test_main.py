import pytest
from fastapi.testclient import TestClient

from main import app

ORNEK = {"baslik": "İlk yazı", "icerik": "Merhaba!", "yazar": "Ayşe"}


@pytest.fixture
def istemci(tmp_path, monkeypatch):
    # Her test kendi geçici veritabanını kullanır
    monkeypatch.setenv("BLOG_DB", str(tmp_path / "test.db"))
    with TestClient(app) as client:
        yield client


def test_olustur_ve_getir(istemci):
    yanit = istemci.post("/yazilar", json=ORNEK)
    assert yanit.status_code == 201
    yazi_id = yanit.json()["id"]
    assert istemci.get(f"/yazilar/{yazi_id}").json()["baslik"] == "İlk yazı"


def test_listele(istemci):
    istemci.post("/yazilar", json=ORNEK)
    istemci.post("/yazilar", json=ORNEK)
    assert len(istemci.get("/yazilar").json()) == 2
    assert len(istemci.get("/yazilar?limit=1").json()) == 1


def test_guncelle(istemci):
    yazi_id = istemci.post("/yazilar", json=ORNEK).json()["id"]
    yeni = {**ORNEK, "baslik": "Yeni başlık"}
    yanit = istemci.put(f"/yazilar/{yazi_id}", json=yeni)
    assert yanit.status_code == 200
    assert yanit.json()["baslik"] == "Yeni başlık"


def test_sil(istemci):
    yazi_id = istemci.post("/yazilar", json=ORNEK).json()["id"]
    assert istemci.delete(f"/yazilar/{yazi_id}").status_code == 204
    assert istemci.get(f"/yazilar/{yazi_id}").status_code == 404


def test_bos_baslik_reddedilir(istemci):
    yanit = istemci.post("/yazilar", json={**ORNEK, "baslik": "   "})
    assert yanit.status_code == 422


def test_olmayan_yazi(istemci):
    assert istemci.get("/yazilar/999").status_code == 404
    assert istemci.put("/yazilar/999", json=ORNEK).status_code == 404
    assert istemci.delete("/yazilar/999").status_code == 404
