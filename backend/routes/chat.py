from fastapi import APIRouter
from ai.chatbot import chatbot_response

router = APIRouter()

@router.get("/chat")
def chat(q:str):
    return {"response": chatbot_response(q)}
