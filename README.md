# Internal Knowledge Base Bot (IKB-Bot)

## Project Overview
The IKB-Bot is a **RAG-based (Retrieval-Augmented Generation)** conversational assistant designed to solve the problem of internal workplace info being "trapped" in static documents. It provides a "single point of truth" by only answering based on verified internal HR policies.

## 🚀 Current Milestone: Week 4 (Full-Stack RAG Integration)
We have successfully completed Phase 2 of development, transforming our retrieval engine into a fully interactive, end-to-end AI application.
* **LLM Generation:** Integrated the **Gemini 2.5 Flash API** to synthesize human-readable, conversational answers from our retrieved data.
* **Anti-Hallucination Guardrails:** Implemented strict prompt engineering. The system is securely boxed in to rely *only* on FAISS-retrieved context, politely refusing to answer out-of-domain questions to prevent policy hallucinations.
* **Frontend UI Connection:** Built a responsive **React.js** chat interface using Vite, successfully bridging the gap to our FastAPI backend via REST endpoints.
* **Rich Text Rendering:** Upgraded the UI with `react-markdown` to support clean formatting (bullet points, bold headers) for readable policy presentation.
* **Automated Data Pipeline:** The backend now seamlessly auto-loads the FAISS index upon server startup, linking the raw PDF data directly to the live chat interface.

## 🕰️ Project History: Weeks 1-3 (The Retrieval Layer)
* **Data Ingestion:** Processed 17+ core HR documents (Casual Leave, Sick Leave, Code of Conduct, etc.).
* **Chunking Strategy:** Implemented "Sliding Window" chunking (500 characters with 50-character overlap) to maintain semantic context.
* **Vector DB:** Built a high-speed search index using **FAISS** and **all-MiniLM-L6-v2** embeddings.
* **Backend API:** Built a **FastAPI** service to handle real-time retrieval queries.

## Technical Stack
* **Backend:** Python / FastAPI
* **Vector DB:** FAISS (Facebook AI Similarity Search)
* **Embeddings:** Sentence-Transformers (`all-MiniLM-L6-v2`)
* **LLM Engine:** Google Gemini 2.5 Flash API
* **Frontend:** React.js + Vite + React-Markdown

## The Squad (Group 92)
* **Lead / PM:** Bantu Narendhra
* **Data Architect:** Radharapu Adwithi
* **AI/Backend Lead:** Vegulla Sai Dhanush
* **Frontend/UI Lead:** Mallela Nithish Reddy
* **QA & Prompt Engineer:** Chennuri Charanya

## Next Steps: Final Polish & Presentation
* Finalizing the project slide deck and speaking scripts for the team.
* Conducting rigorous mock Q&A sessions to test the bot's accuracy against edge-case employee queries.
* Final UI refinements and code cleanup before the academic presentation.