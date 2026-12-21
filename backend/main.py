from fastapi import FastAPI
from pydantic import BaseModel
from rag_app import ask_question

# Initialize FastAPI
app = FastAPI(title="Spotify RAG API")


# Define the request structure
class QuestionRequest(BaseModel):
    question: str


# Health check endpoint
@app.get("/")
def home():
    return {"message": "RAG Backend is running!"}


# Question-answering endpoint
@app.post("/ask")
def ask(request: QuestionRequest):

    answer = ask_question(request.question)

    return {
        "question": request.question,
        "answer": answer
    }