from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI(title="Enterprise GraphRAG API")
class Query(BaseModel):
    question: str
@app.get("/health")
def health():
    return {"status": "ok"}
@app.post("/query")
def query(payload: Query):
    # Connect this endpoint to the notebook's ask_enterprise function
    return {"question": payload.question,
            "message": "Load the retrieval pipeline module to serve live answers."}