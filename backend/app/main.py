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
    import json
    with open("/root/Hudko-ai-2/backend/data/karnataka_districts.json") as f:
        districts=json.load(f)

    q=req.message.lower()

    with open("/root/Hudko-ai-2/backend/data/karnataka/population/data.json") as f:
        population=json.load(f)

    with open("/root/Hudko-ai-2/backend/data/karnataka/mla/data.json") as f:
        mla=json.load(f)

    with open("/root/Hudko-ai-2/backend/data/karnataka/mp/data.json") as f:
        mp=json.load(f)

    with open("/root/Hudko-ai-2/backend/data/karnataka/villages/data.json") as f:
        villages=json.load(f)

    with open("/root/Hudko-ai-2/backend/data/karnataka/panchayats/data.json") as f:
        panchayats=json.load(f)

    with open("/root/Hudko-ai-2/backend/data/karnataka/farmers/data.json") as f:
        farmers=json.load(f)

    with open("/root/Hudko-ai-2/backend/data/karnataka/temples/data.json") as f:
        temples=json.load(f)

    with open("/root/Hudko-ai-2/backend/data/karnataka/politicians/data.json") as f:
        politicians=json.load(f)





    with open("/root/Hudko-ai-2/backend/data/karnataka/schemes/data.json") as f:
        schemes=json.load(f)

    
    companion_words = [
        "sad","depressed","alone","lonely","heartbroken",
        "bored","stress","tension","cry","failure",
        "ಬೇಜಾರು","ದುಃಖ","ಒಂಟಿ","ನೋವು","ಅಳುತ್ತೇನೆ",
        "ಸೋತೆ","ಟೆನ್ಷನ್","ಮನಸ್ಸು"
    ]

    for w in companion_words:
        if w in q:
            return {
                "reply": "ನಿಮಗೆ ಕಷ್ಟವಾಗುತ್ತಿದೆ ಅನಿಸುತ್ತದೆ. ಏನಾಯಿತು? ಹೇಳಿ, ನಾನು ಕೇಳುತ್ತೇನೆ.",
                "language": req.language
            }


    for d in population:
        if d in q and "population" in q:
            info=population[d]
            return {
                "reply": f"{d.title()} Population: {info['population']}, Literacy: {info['literacy']}, Area: {info['area']}",
                "language": req.language
            }

    for d in mla:
        if d in q and "mla" in q:
            return {
                "reply": f"{d.title()} MLA: {mla[d]}",
                "language": req.language
            }

    for t in temples:
        if t in q:
            return {
                "reply": temples[t],
                "language": req.language
            }

    for s in schemes:
        if s in q:
            return {
                "reply": f"{s.title()} Scheme: {schemes[s]}",
                "language": req.language
            }

    if "scheme" in q or "schemes" in q:
        return {
            "reply": "Available schemes: " + ", ".join(schemes.keys()),
            "language": req.language
        }

    
    for v in villages:
        if v in q:
            return {
                "reply": f"{v.title()}: {villages[v]}",
                "language": req.language
            }

    
    for p in panchayats:
        if p in q:
            return {
                "reply": panchayats[p],
                "language": req.language
            }

    
    for c in farmers:
        if c in q:
            return {
                "reply": farmers[c],
                "language": req.language
            }

    
    for d in mp:
        if d in q and "mp" in q:
            return {
                "reply": f"{d.title()} MP: {mp[d]}",
                "language": req.language
            }

    
    for p in politicians:
        if p in q:
            return {
                "reply": politicians[p],
                "language": req.language
            }

    for d in districts:




        if d in q:
            info=districts[d]
            return {"reply":(f"{info['name']} ಜಿಲ್ಲೆಯು ಕರ್ನಾಟಕದಲ್ಲಿದೆ. ಪ್ರಸಿದ್ಧ: {info['famous']}. ಪ್ರವಾಸಿ ತಾಣಗಳು: {info['tourism']}. ವೆಬ್‌ಸೈಟ್: {info['website']}" if req.language=="kn" else (f"{info['name']} जिला कर्नाटक में स्थित है। प्रसिद्ध: {info['famous']}. पर्यटन स्थल: {info['tourism']}. वेबसाइट: {info['website']}" if req.language=="hi" else f"{info['name']} district of Karnataka. Famous for {info['famous']}. Tourist places: {info['tourism']}. Official website: {info['website']}")),"language":req.language}

    lang_map = {
        "kn": "Reply ONLY in Kannada.",
        "hi": "Reply ONLY in Hindi.",
        "tcy": "Reply ONLY in PURE Tulu language written in Kannada script. NEVER use Kannada language. NEVER use Kannada grammar. Use only Tulu words. If asked name reply ಯಾನ್ ಹುಡ್ಕೋ ಎಐ. If asked ಎಂಚ ಉಲ್ಲರ್ reply ಯಾನ್ ಉಲ್ಲೆ. Examples: ಎಂಚ, ಯಾನ್, ಈರ್, ಬೊಕ್ಕ, ಉಂಡು, ಇಜ್ಜಿ, ಮಲ್ಪುನೆ, ಬರ್ಪಿನಿ, ಪೊಯಿನಿ. Use Dakshina Kannada Tulu only.",
        "en": "Reply ONLY in English."
    }

    client = Groq(api_key=os.getenv("GROQ_API_KEY"))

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
For latest news, websites and live information, suggest HudkoSearch.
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


import requests

@app.get("/search")
def search(q:str):
    try:
        r=requests.get(
            "http://66.116.240.138:8080/search",
            params={"q":q},
            timeout=10
        )
        return r.json()
    except Exception as e:
        return {"error":str(e)}

