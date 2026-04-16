import os
from pypdf import PdfReader # Ensure you 'pip install pypdf'

def load_documents(folder_path):
    documents = []
    for filename in os.listdir(folder_path):
        # Handle PDFs
        if filename.endswith(".pdf"):
            reader = PdfReader(os.path.join(folder_path, filename))
            text = ""
            for page in reader.pages:
                text += page.extract_text() + " "
            documents.append({"source": filename, "text": text})
        
        # Keep .txt support
        elif filename.endswith(".txt"):
            with open(os.path.join(folder_path, filename), "r", encoding="utf-8") as f:
                documents.append({"source": filename, "text": f.read()})
    return documents