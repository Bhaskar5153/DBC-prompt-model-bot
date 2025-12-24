from fastapi import FastAPI
from pydantic import BaseModel
from app.genai_service.llm_call import llm_service


app = FastAPI(title="TaxBot For Khazipur", version="1.0.0")

class Query(BaseModel):
    question: str


@app.post("/ask")
async def ask_question(payload: Query):
    answer = llm_service.get_response(payload.question)
    return {'answer': answer}


@app.get("/")
async def root():
    return {"Message": "Khazipur TaxBot API is running..."}

