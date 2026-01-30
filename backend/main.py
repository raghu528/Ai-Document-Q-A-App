from fastapi import FastAPI
from api.upload import router as upload_router
from api.chat import router as chat_router
from api.summary import router as summary_router

app = FastAPI(title="AI Document & Media QnA App")

app.include_router(upload_router, prefix="/upload", tags=["Upload"])
app.include_router(chat_router, prefix="/chat", tags=["Chat"])
app.include_router(summary_router, prefix="/summary", tags=["Summary"])

@app.get("/")
def root():
    return {"status": "Server running successfully"}
