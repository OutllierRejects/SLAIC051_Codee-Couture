from pydantic import BaseModel
from typing import List, Dict, Any

class TextRequest(BaseModel):
    text: str

class PlanRequest(BaseModel):
    plan: List[Dict[str, Any]]

class ImageRequest(BaseModel):
    file_path: str
