import requests
import config

def enrich_indicator(value: str, source: str | None = None):
    feed = source or config.DEFAULT_ENRICHMENT_URL
    url = f"{feed}?value={value}"
    response = requests.get(url, timeout=3)
    response.raise_for_status()
    return response.json()
