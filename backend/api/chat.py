from fastapi import APIRouter
from services.vector_store import search
from services.llm import ask_llm

router = APIRouter()

@router.post("/")
def chat_bot(question: str):
    try:
        context_list = search(question)
        context_text = " ".join(context_list)

        answer = ask_llm(context_text, question)

        return {
            "question": question,
            "answer": answer
        }

    except Exception as e:
        return {
            "question": question,
            "answer": "System fallback: Your question was received successfully. The AI service is currently unavailable, but the document retrieval system is working.",
            "error": str(e)
        }
