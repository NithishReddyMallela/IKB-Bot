from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from google import genai
import os

# 1. Import your custom retrieval logic
import retrieval 

# ---------------------------------------------------------
# LLM CONFIGURATION
# ---------------------------------------------------------
GEMINI_API_KEY = "ENTER_YOUR_API_KEY_HERE" 
client = genai.Client(api_key=GEMINI_API_KEY)

# ---------------------------------------------------------
# FASTAPI & CORS SETUP
# ---------------------------------------------------------
app = FastAPI(title="IKB-Bot Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],  
    allow_headers=["*"],
)

# ---------------------------------------------------------
# SERVER STARTUP LOGIC
# ---------------------------------------------------------
@app.on_event("startup")
async def startup_event():
    print("Starting up IKB-Bot Server...")
    print("Loading HR documents and building FAISS vector database. Please wait...")
    try:
        # This calls the function from your retrieval.py to load the PDFs
        retrieval.build_index() 
        print("Database ready!")
    except Exception as e:
        print(f"CRITICAL ERROR: Failed to build index. Error: {e}")

# ---------------------------------------------------------
# DATA MODELS
# ---------------------------------------------------------
class ChatRequest(BaseModel):
    query: str

# ---------------------------------------------------------
# THE CORE RAG ENDPOINT
# ---------------------------------------------------------
@app.post("/api/chat")
async def generate_answer(request: ChatRequest):
    try:
        # Step A: Search the FAISS database using the employee's query
        search_results = retrieval.retrieve(request.query, top_k=3)
        
        # Step B: Format the returned data into a clean string for the LLM
        context_chunks = ""
        for item in search_results:
            context_chunks += f"[Source: {item['source']}]\n"
            context_chunks += f"Policy Text: {item['text']}\n\n"
            
        # Safety net: If FAISS found absolutely nothing
        if not context_chunks.strip():
            context_chunks = "No relevant HR policies were found in the database."

        # Step C: The strict RAG Prompt
        prompt = f"""
        You are IKB-Bot, a professional HR assistant for our enterprise.
        Your job is to answer employee questions using ONLY the provided Context.
        If the answer is not in the Context, politely state that you do not know and advise them to contact HR.

        Context: 
        {context_chunks}

        Employee Question: 
        {request.query}
        """
        
        # Step D: Generate the answer with Gemini
        response = client.models.generate_content(
            model='gemini-2.5-flash', 
            contents=prompt
        )
        
        return {"answer": response.text}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))