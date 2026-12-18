from fastapi import APIRouter, HTTPException
from app.modules.chatbot.schemas import ChatRequest, ChatResponse
from app.modules.chatbot.service import ask_chatbot

router = APIRouter(
    prefix="/chatbot",
    tags=["Chatbot"],
)

@router.post("/ask", response_model=ChatResponse)
async def ask_chatbot_endpoint(request: ChatRequest):
    try:
        reply = ask_chatbot(request.question)
        return ChatResponse(reply=reply)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Chatbot error: {str(e)}")