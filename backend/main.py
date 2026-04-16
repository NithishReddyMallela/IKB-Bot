from fastapi import FastAPI
from retrieval import retrieve, build_index
 
app = FastAPI()
 
@app.on_event("startup")
def startup_event():
    build_index("docs")
 
@app.get("/retrieve")
def retrieve_docs(query: str):
    return retrieve(query)