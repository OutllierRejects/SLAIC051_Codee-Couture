from crewai import Tool
from typing import Any, Dict

async def _apply_personalization(inputs: Dict[str, Any]) -> Dict[str, Any]:
    plan = inputs.get("plan", {})
    prefs = inputs.get("preferences", {})
    for line in plan.get("lines", []):
        line["personalization"] = {
            "brand_match": any(b.lower() in line.get("sku", "").lower() for b in prefs.get("preferred_brands", []))
        }
    return plan

PersonalizationTool = Tool(
    name="apply_personalization",
    description="Annotate plan with user preference matches (brand/dietary).",
    func=_apply_personalization,
    asynchronous=True,
)
