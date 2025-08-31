from typing import Any, Dict
import httpx
from tenacity import retry, stop_after_attempt, wait_exponential

class BaseAPI:
    def __init__(self, base_url: str, headers: Dict[str, str] | None = None):
        self.base_url = base_url.rstrip("/")
        self.headers = headers or {}

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=0.5, min=1, max=8))
    async def get(self, path: str, params: Dict[str, Any] | None = None):
        url = f"{self.base_url}/{path.lstrip('/')}"
        async with httpx.AsyncClient(timeout=20.0) as client:
            r = await client.get(url, params=params, headers=self.headers)
            r.raise_for_status()
            return r.json()
