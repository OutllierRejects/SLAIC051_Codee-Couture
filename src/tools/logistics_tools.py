from crewai import Tool
from typing import Any, Dict

async def _plan_logistics(inputs: Dict[str, Any]) -> Dict[str, Any]:
    plan = inputs.get("plan", {})
    location = inputs.get("location", None)
    vendor_base_eta = {"Keells": 3, "Cargills": 4, "Glomark": 2, "Onlinekade": 1}
    vendor_delivery_fee = {"Keells": 350, "Cargills": 300, "Glomark": 400, "Onlinekade": 250}

    delivery: Dict[str, Dict[str, int | float]] = {}
    for line in plan.get("lines", []):
        v = line["vendor"]
        delivery[v] = {
            "eta_hours": vendor_base_eta.get(v, 4),
            "delivery_fee": vendor_delivery_fee.get(v, 300),
        }
    plan["logistics"] = delivery
    plan["delivery_mode"] = "multi-vendor consolidated"
    return plan

LogisticsTool = Tool(
    name="plan_logistics",
    description="Estimate vendor delivery ETAs/fees and consolidation plan.",
    func=_plan_logistics,
    asynchronous=True,
)
