from fastapi import FastAPI
from pydantic import BaseModel
from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI()

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

class StoryRequest(BaseModel):
    topic: str
    genre: str
    length: str

@app.post("/generate-story")
def generate_story(request: StoryRequest):

    prompt = f"""
    Write a {request.length} {request.genre} story about {request.topic}.
    Make it engaging, creative, and well structured.
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",  # Fast & free Groq model
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.8,
        max_tokens=1000
    )

    return {"story": response.choices[0].message.content}