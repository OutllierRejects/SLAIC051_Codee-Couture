from .base import BaseAPI
from ..config import settings

class WFPClient(BaseAPI):
    def __init__(self):
        headers = {"Authorization": f"Bearer {settings.WFP_API_KEY}"} if settings.WFP_API_KEY else {}
        super().__init__(settings.WFP_API_BASE, headers)

    async def search_prices(self, country_code: str = "LKA", commodity: str | None = None):
        params = {"country": country_code}
        if commodity:
            params["commodity"] = commodity
        return await self.get("prices", params)
