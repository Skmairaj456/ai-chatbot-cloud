from fastapi import FastAPI
from pydantic import BaseModel
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

app = FastAPI()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class Request(BaseModel):
    message: str

@app.get("/")
def home():
    return {"message": "AI Chatbot Running 🚀"}

@app.post("/chat")
def chat(req: Request):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": req.message}
        ]
    )

    return {"response": response.choices[0].message.content}