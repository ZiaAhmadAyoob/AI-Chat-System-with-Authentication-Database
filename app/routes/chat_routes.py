from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from fastapi import APIRouter
from app.auth import get_user
from app.models import ChatMessage
from app.services.llm_service import chat, get_chat_history
from app.database import get_db
from sqlalchemy.orm import Session
from app.schemas import UserCreate, LLMRequest


router = APIRouter()

@router.post("/chat")
def user_chat(
    request: LLMRequest,
    current_user: str = Depends(get_user),
    db: Session = Depends(get_db)
):
    return chat(request, current_user, db)

@router.get("/chat/history")
def chat_history(
    current_user: str = Depends(get_user),
    db: Session = Depends(get_db)
):
    return get_chat_history(current_user, db)