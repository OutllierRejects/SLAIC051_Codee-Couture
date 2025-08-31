from typing import List, Dict, Any
from ..config import settings

class VendorCatalogs:
    """Adapters for vendor catalogs. Use API if available; otherwise mock data.
       NO web scraping is performed here.
    """

    async def search(self, items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        if settings.VENDOR_API_MODE == "live":
            raise NotImplementedError("Live vendor APIs not configured.")
        return await self._mock_search(items)

    async def _mock_search(self, items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        offers: List[Dict[str, Any]] = []
        vendors = ["Keells", "Cargills", "Glomark", "Onlinekade"]
        base_prices = {"milk": 460.0, "rice": 220.0, "eggs": 55.0, "sugar": 250.0}
        for item in items:
            name = item["name"].lower()
            unit_price = base_prices.get(name, 300.0)
            for v in vendors:
                offers.append({
                    "vendor": v,
                    "sku": f"{name}-{v[:3].upper()}-001",
                    "name": name,
                    "price": unit_price * 1.0,
                    "currency": "LKR",
                    "availability": "in_stock",
                    "meta": {"brand": "Generic", "unit": item.get("unit", "unit")}
                })
        return offers
