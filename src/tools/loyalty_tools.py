from crewai import Tool
from typing import Any, Dict

async def _apply_loyalty(inputs: Dict[str, Any]) -> Dict[str, Any]:
    plan = inputs.get("plan", {})
    loyalty = inputs.get("loyalty", {})
    for line in plan.get("lines", []):
        v = line["vendor"]
        if loyalty.get(v):
            line["loyalty_saving"] = round(0.02 * line["line_total"], 2)
            line["line_total"] = round(line["line_total"] - line["loyalty_saving"], 2)
    total = sum(l.get("line_total", 0.0) for l in plan.get("lines", []))
    plan["total"] = total
    return plan

LoyaltyTool = Tool(
    name="apply_loyalty",
    description="Apply loyalty/points/bank offers to reduce total cost.",
    func=_apply_loyalty,
    asynchronous=True,
)
