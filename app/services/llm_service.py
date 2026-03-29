from fastapi import Depends, HTTPException
from app.models import User, Analysis
from app.auth import get_user
from app.models import ChatMessage
from sqlalchemy.orm import Session
from app.database import get_db   
from google import genai
from google.genai import types
import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

def model_response(prompt: str) -> str:
    client = genai.Client(api_key=GEMINI_API_KEY)
    
    strict_prompt = f"{prompt}\n\n(IMPORTANT: The answer should be clear and complete. Keep the answer in 300 characters within 2-3 sentences.)"
    response = client.models.generate_content(
        model='gemini-3.1-pro-preview',
        contents=strict_prompt
        # config=types.GenerateContentConfig(
        #     max_output_tokens=300, 
        # )
    )
    ai_text = response.text
    if ai_text is None:
        return "The AI could not generate a response (likely blocked by Google's safety filters)."   
    return ai_text.strip()

def chat(request, current_user: str = Depends(get_user), db: Session = Depends(get_db)):

    raw_ai_response = model_response(request.prompt)
    
    new_chat = ChatMessage(
        user_id=current_user,
        prompt=request.prompt,
        response=raw_ai_response
    )

    db.add(new_chat)
    db.commit()
    db.refresh(new_chat) 
    return {"response": raw_ai_response,"Len": len(raw_ai_response)}
 
def get_chat_history(current_user: str = Depends(get_user),
    db: Session = Depends(get_db)):
    chats = db.query(ChatMessage).filter(ChatMessage.user_id == current_user).all()
    return chats