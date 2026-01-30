from fastapi import APIRouter
from services.llm import ask_llm

router = APIRouter()

@router.post("/")
def summarize(text: str):
    summary = ask_llm(text, "Summarize this content in simple and clear points")
    return {"summary": summary}
