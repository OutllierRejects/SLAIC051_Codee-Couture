from crewai import Tool
from typing import Any, Dict
import uuid

async def _place_orders(inputs: Dict[str, Any]) -> Dict[str, Any]:
    plan = inputs.get("plan", {})
    return {"order_reference": str(uuid.uuid4()), "status": "placed", "plan": plan}

ExecutionTool = Tool(
    name="place_orders",
    description="Place multi-vendor orders via partner APIs (mock in this template).",
    func=_place_orders,
    asynchronous=True,
)
