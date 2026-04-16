import os
# Keep your SSL bypass if you are on a restricted network
os.environ["HF_HUB_DISABLE_SSL_VERIFICATION"] = "1"

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from ingestion import load_documents
from chunking import chunk_text

# Change: Switched to 'all-MiniLM-L6-v2' for better HR policy accuracy
model = SentenceTransformer(
    "all-MiniLM-L6-v2",
    device="cpu"
)

texts = []
metadata = []
index = None

def build_index(docs_path="../docs"): # Change: Added '../' to match your folder screenshot
    global texts, metadata, index

    # Safety check for folder existence
    if not os.path.exists(docs_path):
        raise FileNotFoundError(f"The directory {docs_path} was not found.")

    docs = load_documents(docs_path)

    for doc in docs:
        chunks = chunk_text(doc["text"])
        for chunk in chunks:
            texts.append(chunk)
            metadata.append(doc["source"])

    if not texts:
        raise ValueError("No documents found in the 'docs' folder. Index not built.")

    # Convert to embeddings
    embeddings = model.encode(texts, convert_to_numpy=True)

    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings.astype('float32')) # Ensure float32 for FAISS stability
    print(f"Successfully indexed {len(texts)} chunks from {len(docs)} documents.")

def retrieve(query, top_k=3):
    if index is None:
        raise ValueError("Index not initialized. Run build_index() first.")

    query_embedding = model.encode([query])
    distances, indices = index.search(np.array(query_embedding).astype('float32'), top_k)

    results = []
    for rank, idx in enumerate(indices[0]):
        # Change: Added check (idx != -1) to prevent crashing on empty matches
        if idx != -1 and idx < len(texts):
            results.append({
                "rank": rank + 1,
                "text": texts[idx],
                "source": metadata[idx],
                "score": float(distances[0][rank]) # Distance: lower is better (more similar)
            })

    return results