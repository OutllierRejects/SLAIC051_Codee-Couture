from .base import BaseAPI
from ..config import settings

class WorldBankAPI(BaseAPI):
    def __init__(self):
        super().__init__(settings.WORLD_BANK_API_BASE)

    async def food_price_trends(self, country_code: str = "LKA"):
        path = f"v2/country/{country_code}/indicator/FP.CPI.TOTL?format=json"
        return await self.get(path)
