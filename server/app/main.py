from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Query(BaseModel):
    text: str

@app.get("/")

def home():
    return {"message": "Hello, World!"}

@app.post("/chat")

def chat(query: Query):
    return {
        "input": query.text,
        "output": f"Echo: {query.text}"
    }