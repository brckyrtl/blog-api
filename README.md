# Blog REST API

FastAPI ve SQLite ile yazılmış blog API'si.

## Kurulum
```
pip install -r requirements.txt
```

## Çalıştırma
```
python -m uvicorn main:app --reload
```
Etkileşimli belge: http://127.0.0.1:8000/docs

## Uç noktalar
| Yöntem | Adres | Açıklama |
|---|---|---|
| GET | /yazilar | Yazıları listeler (`limit`, `atla`) |
| GET | /yazilar/{id} | Tek yazıyı getirir |
| POST | /yazilar | Yeni yazı ekler |
| PUT | /yazilar/{id} | Yazıyı günceller |
| DELETE | /yazilar/{id} | Yazıyı siler |

## Testler
```
python -m pytest
```

> Not: Kimlik doğrulama yoktur. Yalnızca öğrenme ve yerel kullanım içindir.
