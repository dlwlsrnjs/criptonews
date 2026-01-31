import requests
from .base import NewsAPIBase
from typing import List, Dict, Any

class CoinDeskAPI(NewsAPIBase):
    BASE_URL = "https://data-api.coindesk.com/news/v1/article/list"

    def __init__(self, api_key: str):
        self.api_key = api_key

    def fetch_news(self, lang="EN", limit=10, categories=None) -> List[Dict[str, Any]]:
        params = {"lang": lang, "limit": limit}
        if categories:
            params["categories"] = categories
        headers = {"Authorization": f"Bearer {self.api_key}"}
        resp = requests.get(self.BASE_URL, params=params, headers=headers, timeout=20)
        resp.raise_for_status()
        data = resp.json()
        return data.get("data", data.get("Data", []))
