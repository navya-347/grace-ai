import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY", "add-your-groq-key-here"))

def detect_emotion(text: str) -> str:
    prompt = f"""
Analyze the emotion in this message and respond with ONLY one word from this list:
happy, sad, anxious, angry, lonely, hopeless, tired, lost, grateful, crisis

Message: "{text}"

Respond with only the single emotion word, nothing else.
"""
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=10
    )
    emotion = response.choices[0].message.content.strip().lower()
    valid = ["happy", "sad", "anxious", "angry", "lonely", "hopeless", "tired", "lost", "grateful", "crisis"]
    return emotion if emotion in valid else "sad"

def generate_response(text: str, emotion: str, grace_title: str = "my child") -> str:
    tone_map = {
        "happy": "joyful, warm, and celebratory",
        "sad": "gentle, warm, and deeply compassionate",
        "anxious": "calm, reassuring, and peaceful",
        "angry": "understanding, patient, and non-judgmental",
        "lonely": "warm, present, and deeply caring",
        "hopeless": "gently hopeful, tender, and encouraging",
        "tired": "soft, restful, and nurturing",
        "lost": "guiding, clear, and reassuring",
        "grateful": "joyful and celebratory",
        "crisis": "deeply caring, urgent, and safe"
    }

    tone = tone_map.get(emotion, "warm and compassionate")

    prompt = f"""
You are Grace, a warm and faith-based emotional companion.
The user is feeling {emotion}. Respond in a {tone} tone.
Address the user as "{grace_title}" naturally within your response — not at the start of every sentence, but warmly where it fits.
Keep your response to 2-3 sentences maximum.
Be human, genuine, and caring. Do not be robotic or formal.
Do not mention that you are an AI.
Do not use hashtags or emojis.

User message: "{text}"
"""
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=150
    )
    return response.choices[0].message.content.strip()