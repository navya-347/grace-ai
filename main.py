from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from emotions import detect_emotion, generate_response
from bible import get_verse, is_crisis
from auth import router as auth_router
from database import journals_collection, users_collection
from datetime import datetime
import os, subprocess, sys, threading, time, webbrowser

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
app.include_router(auth_router, prefix="/auth")

class MessageRequest(BaseModel):
    message: str

class DeleteRequest(BaseModel):
    created_at: str

def decode_token(token: str):
    from jose import jwt
    actual_token = token.replace("Bearer ", "")
    payload = jwt.decode(actual_token, "grace_ai_secret_key_2024", algorithms=["HS256"])
    return payload.get("sub")

def get_grace_title(email: str) -> str:
    if not email:
        return "my child"
    user = users_collection.find_one({"email": email})
    return user.get("grace_title", "my child") if user else "my child"

@app.get("/")
async def serve_login():
    return FileResponse("login.html")

@app.get("/index")
async def serve_index():
    return FileResponse("index.html")

@app.get("/journal")
async def serve_journal():
    return FileResponse("journal.html")

@app.post("/chat")
async def chat(req: MessageRequest, token: str = Header(None, alias="Authorization")):
    grace_title = "my child"
    if token and token.startswith("Bearer "):
        try:
            email = decode_token(token)
            grace_title = get_grace_title(email)
        except:
            raise HTTPException(status_code=401, detail="Invalid token")

    text = req.message.strip()

    if is_crisis(text):
        verse = get_verse("crisis")
        return {
            "emotion": "crisis",
            "response": f"I hear you, {grace_title}, and I want you to know you are not alone. Your life has profound value and meaning. Please reach out to someone who can help right now.",
            "verse": verse,
            "crisis": True,
            "crisis_resources": {
                "iCall": "9152987821",
                "Vandrevala": "1860-2662-345",
                "iCall_chat": "https://icallhelpline.org"
            }
        }

    emotion = detect_emotion(text)
    response = generate_response(text, emotion, grace_title)
    verse = get_verse(emotion)
    return {"emotion": emotion, "response": response, "verse": verse, "crisis": False}

@app.post("/journal/save")
async def save_journal(req: MessageRequest, token: str = Header(None, alias="Authorization")):
    if not token or not token.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Login required")
    try:
        email = decode_token(token)
    except:
        raise HTTPException(status_code=401, detail="Invalid token")

    grace_title = get_grace_title(email)
    text = req.message.strip()
    emotion = detect_emotion(text)
    response = generate_response(text, emotion, grace_title)
    verse = get_verse(emotion)

    journals_collection.insert_one({
        "email": email,
        "text": text,
        "emotion": emotion,
        "grace_response": response,
        "verse": verse,
        "created_at": datetime.utcnow()
    })

    return {"emotion": emotion, "response": response, "verse": verse, "saved": True, "crisis": False}

@app.get("/journal/entries")
async def get_journal(token: str = Header(None, alias="Authorization")):
    if not token or not token.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Login required")
    try:
        email = decode_token(token)
    except:
        raise HTTPException(status_code=401, detail="Invalid token")

    entries = list(journals_collection.find(
        {"email": email}, {"_id": 0}
    ).sort("created_at", -1).limit(50))

    for e in entries:
        e["created_at"] = e["created_at"].strftime("%d %b %Y, %I:%M %p")

    return {"entries": entries}

@app.delete("/journal/delete")
async def delete_journal(req: DeleteRequest, token: str = Header(None, alias="Authorization")):
    if not token or not token.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Login required")
    try:
        email = decode_token(token)
    except:
        raise HTTPException(status_code=401, detail="Invalid token")

    journals_collection.delete_one({"email": email, "created_at": {"$regex": req.created_at[:10]}})
    return {"deleted": True}

@app.get("/{full_path:path}")
async def catch_all(full_path: str):
    return FileResponse("login.html")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)