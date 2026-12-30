from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500", "http://localhost:5500","https://ai-chatbot-omega-six-92.vercel.app"],
    allow_methods=["*"],
    allow_headers=["*"]
)

client = OpenAI(
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("LLM_BASE_URL")
)

class ChatRequest(BaseModel):
    message: str
    history: list = []

@app.post("/chat")
def chat(request: ChatRequest):

    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful AI assistant. "
                "Use the preceding conversation history to understand pronouns "
                "and references. If the context does not identify the subject, "
                "ask a clarifying question."
            )
        }
    ]

    messages.extend(request.history)
    messages.append({
        "role": "user",
        "content": request.message
    })

    response = client.chat.completions.create(
        model=os.getenv("LLM_MODEL"),
        messages=messages
    )

    return {
        "reply": response.choices[0].message.content
    }
