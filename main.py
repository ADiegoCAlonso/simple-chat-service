import time
import uuid
from typing import List, Optional
from fastapi import FastAPI
from pydantic import BaseModel, Field

# Initialize the API
app = FastAPI(title="OpenAI Compatible Chatbot")

# --- Original Simple Models ---
class UserRequest(BaseModel):
    message: str

class BotResponse(BaseModel):
    response: str

# --- OpenAI Compatible Models ---

class Message(BaseModel):
    role: str
    content: str

class OpenAIRequest(BaseModel):
    model: str = "gpt-5-nano" # Default value, though user can send others
    messages: List[Message]
    temperature: Optional[float] = 0.7
    max_tokens: Optional[int] = None

class Choice(BaseModel):
    index: int
    message: Message
    finish_reason: str

class Usage(BaseModel):
    prompt_tokens: int
    completion_tokens: int
    total_tokens: int

class OpenAIResponse(BaseModel):
    id: str
    object: str = "chat.completion"
    created: int
    model: str
    choices: List[Choice]
    usage: Usage

# --- Endpoints ---

@app.get("/")
def read_root():
    return {"status": "Service is running"}

# 1. The Original Endpoint (Simple)
@app.post("/chat", response_model=BotResponse)
def simple_chat(user_request: UserRequest):
    return {"response": "I am a simple bot. I always say this."}

# 2. The OpenAI Compatible Endpoint
@app.post("/v1/chat/completions", response_model=OpenAIResponse)
def openai_chat(request: OpenAIRequest):
    # Log the input
    print(f"Received OpenAI-format request for model: {request.model}")
    
    # Extract the last message content to simulate reading input
    last_user_message = ""
    if request.messages:
        last_user_message = request.messages[-1].content
        print(f"Last user message: {last_user_message}")

    # The Logic: (Still the constant reply, but wrapped in standard format)
    bot_content = "I am a simple bot. I always say this."
    
    # Calculate mock token usage (just character count for simplicity here)
    prompt_tokens = len(last_user_message)
    completion_tokens = len(bot_content)
    
    return {
        "id": f"chatcmpl-{uuid.uuid4()}", # Generates a unique ID
        "object": "chat.completion",
        "created": int(time.time()),
        "model": request.model,
        "choices": [
            {
                "index": 0,
                "message": {
                    "role": "assistant",
                    "content": bot_content
                },
                "finish_reason": "stop"
            }
        ],
        "usage": {
            "prompt_tokens": prompt_tokens,
            "completion_tokens": completion_tokens,
            "total_tokens": prompt_tokens + completion_tokens
        }
    }
