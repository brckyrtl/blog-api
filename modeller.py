"""İstek ve yanıt veri modelleri."""
from pydantic import BaseModel, ConfigDict, Field


class YaziGirdi(BaseModel):
    """Kullanıcının gönderdiği veri."""
    model_config = ConfigDict(str_strip_whitespace=True)

    baslik: str = Field(min_length=1, max_length=150)
    icerik: str = Field(min_length=1)
    yazar: str = Field(min_length=1, max_length=50)


class Yazi(YaziGirdi):
    """API'nin döndürdüğü veri."""
    id: int
    olusturma: str
