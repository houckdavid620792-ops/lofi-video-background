from fastapi import FastAPI, Request
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import time

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class GenerateRequest(BaseModel):
    topic: str
    duration: int

@app.post("/api/generate")
async def generate(req: GenerateRequest):
    topic = req.topic
    duration = req.duration

    def fake_stream():
        yield f"🟡 Received request for topic: {topic}, duration: {duration} mins\n"
        time.sleep(1)
        yield "🎵 Step 1: Generating music...\n"
        time.sleep(2)
        yield "✅ Music saved.\n"
        yield "🎬 Step 2: Generating video...\n"
        time.sleep(2)
        yield "✅ Video generated.\n"
        yield f"VIDEO_URL:https://example.com/videos/{topic.replace(' ', '_')}_{duration}.mp4\n"

    return StreamingResponse(fake_stream(), media_type="text/plain")