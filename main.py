from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from emotions import detect_emotion, generate_response
from bible import get_verse, is_crisis
from auth import router as auth_router
import os, subprocess, sys, threading, time, webbrowser

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

# Include auth routes
app.include_router(auth_router, prefix="/auth")

class MessageRequest(BaseModel):
    message: str

@app.post("/chat")
async def chat(req: MessageRequest):
    text = req.message.strip()
    
    if is_crisis(text):
        verse = get_verse("crisis")
        return {
            "emotion": "crisis",
            "response": "I hear you, and I want you to know you are not alone. Your life has profound value and meaning. Please reach out to someone who can help right now.",
            "verse": verse,
            "crisis": True,
            "crisis_resources": {
                "iCall": "9152987821",
                "Vandrevala": "1860-2662-345",
                "iCall_chat": "https://icallhelpline.org"
            }
        }
    
    emotion = detect_emotion(text)
    response = generate_response(text, emotion)
    verse = get_verse(emotion)
    
    return {
        "emotion": emotion,
        "response": response,
        "verse": verse,
        "crisis": False
    }

if __name__ == "__main__":
    import uvicorn
    
    def run_http_server():
        subprocess.Popen([sys.executable, "-m", "http.server", "3001"],
                        cwd=os.path.dirname(os.path.abspath(__file__)))
    
    def open_browser():
        time.sleep(2)
        webbrowser.open("http://localhost:3001/login.html")
    
    threading.Thread(target=run_http_server).start()
    threading.Thread(target=open_browser).start()
    uvicorn.run(app, host="127.0.0.1", port=8001)