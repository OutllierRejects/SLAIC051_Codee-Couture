from crewai import Tool
from typing import Any, Dict, List
import numpy as np

async def _optimize_basket(inputs: Dict[str, Any]) -> Dict[str, Any]:
    items: List[Dict[str, Any]] = inputs["items"]
    offers: List[Dict[str, Any]] = inputs["offers"]
    budget: float = float(inputs.get("budget", 1e12))

    plan: Dict[str, Any] = {"lines": [], "total": 0.0}
    remaining = budget

    by_item: Dict[str, List[Dict[str, Any]]] = {}
    for off in offers:
        by_item.setdefault(off["name"].lower(), []).append(off)

    for it in items:
        name = it["name"].lower()
        qty = float(it.get("quantity", 1))
        unit_price = np.inf
        best = None
        for off in by_item.get(name, []):
            if off["availability"] != "in_stock":
                continue
            price = float(off["price"]) * qty
            if price < unit_price:
                unit_price = price
                best = off
        if best is not None and unit_price <= remaining:
            plan["lines"].append({"item": name, "vendor": best["vendor"], "sku": best["sku"], "qty": qty, "line_total": unit_price})
            remaining -= unit_price
        else:
            plan.setdefault("unfilled", []).append({"item": name, "qty": qty})

    plan["total"] = budget - remaining
    plan["remaining_budget"] = remaining
    return plan

BasketOptimizationTool = Tool(
    name="optimize_basket",
    description="Compute a cost-efficient basket allocation across vendors under a budget.",
    func=_optimize_basket,
    asynchronous=True,
)
