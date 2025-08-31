from crewai import Tool
from typing import Any, Dict, List
from ..api_clients.wfp import WFPClient
from ..api_clients.sl_open_data import SLOpenData
from ..api_clients.cbsls import CBSLClient
from ..api_clients.worldbank import WorldBankAPI
from ..api_clients.vendor_catalogs import VendorCatalogs

wfp = WFPClient()
slod = SLOpenData()
cbs = CBSLClient()
wb = WorldBankAPI()
vendors = VendorCatalogs()

async def _get_market_context(_: Dict[str, Any]) -> Dict[str, Any]:
    from asyncio import gather
    wfp_prices, retail_idx, inflation = await gather(
        wfp.search_prices("LKA"),
        slod.retail_indices(),
        cbs.inflation(),
    )
    return {
        "wfp_prices": wfp_prices,
        "retail_indices": retail_idx,
        "inflation": inflation,
    }

async def _search_vendor_offers(inputs: Dict[str, Any]) -> List[Dict[str, Any]]:
    items: List[Dict[str, Any]] = inputs.get("items", [])
    return await vendors.search(items)

DataMarketContextTool = Tool(
    name="market_context",
    description="Fetch macro market context: WFP prices, retail indices, inflation (Sri Lanka).",
    func=_get_market_context,
    asynchronous=True,
)

VendorOfferSearchTool = Tool(
    name="vendor_offers",
    description="Search vendor catalogs for current offers by item list (no scraping).",
    func=_search_vendor_offers,
    asynchronous=True,
)
