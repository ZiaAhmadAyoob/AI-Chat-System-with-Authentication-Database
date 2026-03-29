from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from fastapi import APIRouter
from app.auth import create_user, login, get_user
from app.database import get_db
from app.schemas import UserCreate
from sqlalchemy.orm import Session
router = APIRouter()

@router.post("/login")
def login_user(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    return login(form_data, db)

@router.post("/users",  status_code=201)
def register_user(user: UserCreate,db: Session = Depends(get_db)):
    return create_user(user,db)