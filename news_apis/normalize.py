from typing import Dict, Any, List

def normalize_coindesk(item: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "published_at": item.get("PUBLISHED_ON") or item.get("published_at"),
        "title": item.get("TITLE") or item.get("title"),
        "url": item.get("URL") or item.get("url"),
        "source": item.get("SOURCE") or item.get("source"),
        "lang": item.get("LANG") or item.get("lang"),
        "coins": item.get("categories") or item.get("coins"),
        "sentiment": item.get("sentiment"),
    }


def normalize_newsdataio(item: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "published_at": item.get("pubDate"),
        "title": item.get("title"),
        "url": item.get("link"),
        "source": item.get("source_id"),
        "lang": item.get("language"),
        "coins": item.get("coin"),
        "sentiment": None,
    }

def normalize_cryptopanic(item: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "published_at": item.get("created_at") or item.get("published_at"),
        "title": item.get("title"),
        "url": item.get("url"),
        "source": item.get("source", {}).get("title"),
        "lang": item.get("lang"),
        "coins": item.get("currencies"),
        "sentiment": item.get("vote"),
    }
