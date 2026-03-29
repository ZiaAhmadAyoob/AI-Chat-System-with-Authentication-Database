from dotenv import load_dotenv
from fastapi import FastAPI
from app.routes import auth_routes, chat_routes, protected_routes
from app.database import Base, engine

load_dotenv()

app = FastAPI(
    title="User Management and LLM Chat API",
    description="A FastAPI application for user management, authentication, and LLM-based chat functionality.",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

app.include_router(auth_routes.router)
app.include_router(protected_routes.router)
app.include_router(chat_routes.router)