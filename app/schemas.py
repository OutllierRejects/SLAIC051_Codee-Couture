# app/schemas.py
from typing import List, Optional, Any
from pydantic import BaseModel

class ItemInput(BaseModel):
    name: str
    quantity: Optional[int] = 1
    unit: Optional[str] = "pcs"

class UserInput(BaseModel):
    text: Optional[str] = None
    items: Optional[List[ItemInput]] = None

class ExecuteOrderInput(BaseModel):
    plan: Any
