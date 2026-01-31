import requests
from .base import NewsAPIBase
from typing import List, Dict, Any

class NewsDataIOAPI(NewsAPIBase):
    BASE_URL = "https://newsdata.io/api/1/latest"

    def __init__(self, api_key: str):
        self.api_key = api_key

    def fetch_news(self, q="crypto") -> List[Dict[str, Any]]:
        params = {
            "apikey": self.api_key,
            "q": q
        }
        resp = requests.get(self.BASE_URL, params=params, timeout=20)
        resp.raise_for_status()
        data = resp.json()
        return data.get("results", [])
