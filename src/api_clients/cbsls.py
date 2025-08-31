from .base import BaseAPI
from ..config import settings

class CBSLClient(BaseAPI):
    def __init__(self):
        headers = {"Authorization": f"Bearer {settings.CBSL_API_KEY}"} if settings.CBSL_API_KEY else {}
        super().__init__(settings.CBSL_API_BASE, headers)

    async def inflation(self):
        return await self.get("macro/inflation")

    async def exchange_rates(self):
        return await self.get("fx/rates")
