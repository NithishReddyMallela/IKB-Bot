# Internal Knowledge Base Bot (IKB-Bot) 

### Project Overview
The IKB-Bot is a **RAG-based (Retrieval-Augmented Generation)** conversational assistant designed to solve the problem of internal workplace info being "trapped" in static documents. It provides a "single point of truth" by only answering based on verified internal HR policies.

---

### Week 2 Milestone: The Retrieval Layer
We have successfully completed Phase 1 (Weeks 1-2). 
- **Data Ingestion:** Processed 17+ core HR documents (Casual Leave, Sick Leave, Code of Conduct, etc.).
- **Chunking Strategy:** Implemented "Sliding Window" chunking (500 characters with 50-character overlap) to maintain semantic context.
- **Vector DB:** Built a high-speed search index using **FAISS** and **all-MiniLM-L6-v2** embeddings.
- **Backend API:** Built a **FastAPI** service to handle real-time retrieval queries.

---

### Technical Stack
- **Backend:** Python / FastAPI
- **Vector DB:** FAISS (Facebook AI Similarity Search)
- **Embeddings:** Sentence-Transformers (`all-MiniLM-L6-v2`)
- **Frontend:** React.js + Tailwind CSS (In Progress)

---

### The Squad (Group 92)
- **Lead / PM:** Bantu Narendhra
- **Data Architect:** Radharapu Adwithi
- **AI/Backend Lead:** Vegulla Sai Dhanush
- **Frontend/UI Lead:** Mallela Nithish Reddy
- **QA & Prompt Engineer:** Chennuri Charanya

---

### Next Steps: Week 3
- Integration with **OpenAI API** for the "Generation" phase.
- Implementation of **Citations** and "Anti-Hallucination" guardrails.
- Connecting the React frontend to the retrieval backend."# IKB-Bot" 
