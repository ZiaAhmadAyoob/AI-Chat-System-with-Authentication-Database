from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    name: str
    age: int
    email: EmailStr
    password: str

class AnalysisCreate(BaseModel):
    text: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class LLMRequest(BaseModel):
    prompt: str

class ChatResponse(BaseModel):
    reply: str