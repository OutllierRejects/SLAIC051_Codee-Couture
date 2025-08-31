import pytest
from src.api_clients.vendor_catalogs import VendorCatalogs

@pytest.mark.asyncio
async def test_vendor_mock():
    vc = VendorCatalogs()
    offers = await vc.search([{"name": "milk", "quantity": 2, "unit": "L"}])
    assert len(offers) >= 1
    assert offers[0]["vendor"]
