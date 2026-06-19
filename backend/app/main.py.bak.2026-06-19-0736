from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from groq import Groq
from database import SessionLocal, ChatHistory
import os

app = FastAPI(title="Hudko AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str
    language: str = "en"

@app.get("/")
def home():
    return {"app":"Hudko AI"}

@app.get("/history")
def history():
    db = SessionLocal()
    rows = db.query(ChatHistory).order_by(ChatHistory.id.desc()).limit(100).all()
    data = []
    for row in rows:
        data.append({
            "id": row.id,
            "message": row.user_message,
            "reply": row.ai_reply,
            "language": row.language
        })
    db.close()
    return data

@app.post("/chat")
def chat(req: ChatRequest):

    lang_map = {
        "kn": "Reply ONLY in Kannada.",
        "hi": "Reply ONLY in Hindi.",
        "en": "Reply ONLY in English."
    }

    client = Groq(api_key=os.environ["GROQ_API_KEY"])

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role":"system",
                "content":f"""
You are Hudko AI created by Hudko Search.

Brand Name: Hudko AI

{lang_map.get(req.language, "Reply ONLY in English.")}

Never say you are ChatGPT.
Never say you are Llama.
Always say you are Hudko AI.
"""
            },
            {
                "role":"user",
                "content":req.message
            }
        ]
    )

    answer = response.choices[0].message.content

    db = SessionLocal()
    db.add(
        ChatHistory(
            user_message=req.message,
            ai_reply=answer,
            language=req.language
        )
    )
    db.commit()
    db.close()

    return {
        "reply": answer,
        "language": req.language
    }

from fastapi import UploadFile, File

@app.post('/image')
async def image(prompt:str='', image:UploadFile=File(None)):
    return {'status':'ok','prompt':prompt}

