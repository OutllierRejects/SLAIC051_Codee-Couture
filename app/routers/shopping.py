from fastapi import APIRouter
from typing import List, Dict, Any
import asyncio
from fastapi import UploadFile, File

from app.models.shopping_models import TextRequest, PlanRequest
from crew import process_user_input, run_execution

router = APIRouter(prefix="/chat", tags=["Shopping Assistant"])

@router.post("/text")
async def chat_text(req: TextRequest):
    """Handle user text input and generate shopping plan."""
    result = await process_user_input(text=req.text)
    return result

@router.post("/execute")
async def execute_order(req: PlanRequest):
    """Execute order plan returned from /text."""
    result = await run_execution(req.plan)
    return result


@router.post("/image")
async def chat_image(file: UploadFile = File(...)):
    result = await process_user_input(image_path=file.filename)
    return result
