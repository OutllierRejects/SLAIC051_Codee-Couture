from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

class Item(BaseModel):
    name: str
    quantity: float
    unit: str

class Constraints(BaseModel):
    budget: Optional[float] = None
    preferred_brands: Optional[List[str]] = None
    dietary: Optional[List[str]] = None
    loyalty_ids: Optional[Dict[str, str]] = None

class Location(BaseModel):
    lat: float
    lon: float

class PlanRequest(BaseModel):
    user_id: int
    input_mode: str = Field(description="text|image|bill|digital")
    shopping_items: List[Item]
    constraints: Optional[Constraints] = None
    location: Optional[Location] = None

class PlanResponse(BaseModel):
    plan_id: int
    recommendation: Dict[str, Any]

class OrderRequest(BaseModel):
    plan_id: int

class OrderResponse(BaseModel):
    order_reference: str
    status: str
