from .base import BaseAPI
from ..config import settings

class SLOpenData(BaseAPI):
    def __init__(self):
        headers = {"X-API-KEY": settings.SL_OPEN_DATA_TOKEN} if settings.SL_OPEN_DATA_TOKEN else {}
        super().__init__(settings.SL_OPEN_DATA_BASE, headers)

    async def retail_indices(self):
        return await self.get("retail/indices", {})

    async def products_catalog(self, query: str | None = None):
        params = {"q": query} if query else {}
        return await self.get("retail/products", params)
