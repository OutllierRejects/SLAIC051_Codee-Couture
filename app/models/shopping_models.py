from pydantic import BaseModel
from typing import List, Optional

class ItemInput(BaseModel):
    name: str
    quantity: Optional[int] = 1
    unit: Optional[str] = "pcs"

class UserInput(BaseModel):
    text: Optional[str] = None
    items: Optional[List[ItemInput]] = None
