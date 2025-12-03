# main.py
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional

from memory_extractor import extract_memory
from personality_engine import apply_personality
from llm_client import ask_llm

app = FastAPI(title="Companion AI Assignment")


class MemoryRequest(BaseModel):
    messages: List[str]


class ChatRequest(BaseModel):
    user_message: str
    personality: Optional[str] = "calm_mentor"


@app.post("/extract-memory")
def memory_route(req: MemoryRequest):
    return extract_memory(req.messages)


@app.post("/chat")
def chat_route(req: ChatRequest):
    base = ask_llm(f"User: {req.user_message}\nGive a clear helpful answer.")
    styled = apply_personality(req.personality, req.user_message, base)

    return {
        "personality": req.personality,
        "base_answer": base,
        "styled_answer": styled
    }
