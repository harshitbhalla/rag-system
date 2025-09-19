from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from .rag import query_rag, ingest_document
from .auth import verify_credentials

app = FastAPI()
security = HTTPBasic()

@app.post("/ingest")
def ingest(file_path: str, credentials: HTTPBasicCredentials = Depends(security)):
    if not verify_credentials(credentials):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    return ingest_document(file_path)

@app.post("/query")
def query(question: str, credentials: HTTPBasicCredentials = Depends(security)):
    if not verify_credentials(credentials):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    return query_rag(question)
