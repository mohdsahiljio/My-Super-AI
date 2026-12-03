
import os
import httpx

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="My Super AI Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

AI_BASE_URL = os.getenv("AI_BASE_URL", "").rstrip("/")
AI_API_KEY = os.getenv("AI_API_KEY", "")
AI_MODEL = os.getenv("AI_MODEL", "")


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {
        "app": "My Super AI",
        "status": "Backend is running"
    }


@app.get("/health")
def health():
    return {
        "status": "ok",
        "ai_configured": bool(
            AI_BASE_URL and AI_API_KEY and AI_MODEL
        )
    }


@app.post("/chat")
async def chat(request: ChatRequest):
    message = request.message.strip()

    if not message:
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty"
        )

    if not AI_BASE_URL or not AI_API_KEY or not AI_MODEL:
        raise HTTPException(
            status_code=503,
            detail="AI provider is not configured yet"
        )

    headers = {
        "Authorization": f"Bearer {AI_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": AI_MODEL,
        "messages": [
            {
                "role": "user",
                "content": message
            }
        ]
    }

    try:
        async with httpx.AsyncClient(timeout=60) as client:
            response = await client.post(
                f"{AI_BASE_URL}/chat/completions",
                headers=headers,
                json=payload
            )

        response.raise_for_status()
        data = response.json()

        answer = data["choices"][0]["message"]["content"]

        return {
            "reply": answer,
            "model": AI_MODEL
        }

    except httpx.HTTPStatusError as error:
        raise HTTPException(
            status_code=502,
            detail=f"AI provider error: {error.response.status_code}"
        )
    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Could not get a response from AI provider"
        )
