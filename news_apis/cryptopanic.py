import requests
from .base import NewsAPIBase
from typing import List, Dict, Any

class CryptoPanicAPI(NewsAPIBase):
    BASE_URL = "https://cryptopanic.com/api/developer/v2/posts/"

    def __init__(self, api_key: str):
        self.api_key = api_key

    def fetch_news(self) -> List[Dict[str, Any]]:
        params = {
            "auth_token": self.api_key,
            "public": "true"
        }
        resp = requests.get(self.BASE_URL, params=params, timeout=20)
        resp.raise_for_status()
        data = resp.json()
        return data.get("results", [])
