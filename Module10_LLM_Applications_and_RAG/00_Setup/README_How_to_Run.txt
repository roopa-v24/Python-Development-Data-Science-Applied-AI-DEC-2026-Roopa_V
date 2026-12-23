UPSYNZ · MODULE 10 · LLM APPLICATIONS AND RAG — HOW TO USE THE FILES
====================================================================

1. PYTHON SETUP
   python -m venv .venv
   .venv\Scripts\activate              (macOS/Linux: source .venv/bin/activate)
   pip install -r 00_Setup/requirements.txt

2. OLLAMA (needed for cells marked "RUN ON YOUR MACHINE" and for LLM answers in the API)
   Install from https://ollama.com/download, then:
     ollama pull llama3.2            (answers;  use llama3.2:1b on 8 GB RAM laptops)
     ollama pull nomic-embed-text    (neural embeddings, 768 dimensions)
   Check: http://localhost:11434 shows "Ollama is running". Model names change — see ollama.com/library.

3. 00_Data
   knowledge_base/            sample Upsynz documents (fictional policies written for this course)
     Student_Handbook.pdf     3 pages, with running header/footer for cleaning practice
     Placement_Policy.docx    paragraphs + a table
     FAQ.txt, Course_Syllabus.txt
     Batches_and_Fees.csv
     announcements_raw.txt    messy HTML-style text for Unit 10.8 (not indexed)
   rag_eval_questions.csv     20 answerable + 4 unanswerable questions with expected keyword and source
   rag_toolkit.py             the functions built in Units 10.5–10.20; later notebooks and the API import it
   Keep 00_Data in the module folder: notebooks and the API look for it next to themselves or one level up.

4. NOTEBOOKS (10.1–10.20, 10.22)
   • All loading, cleaning, chunking, offline embeddings, ChromaDB, retrieval, prompt building and
     evaluation cells were executed — outputs are visible.
   • Cells headed "▶ RUN ON YOUR MACHINE" need Ollama; they were not executed and have no outputs.
     Their code was tested against a simulated server that follows the Ollama API, but real answers
     depend on your model and will vary.
   • The offline embedder (TF-IDF) lets the whole pipeline run without Ollama; switch to
     OllamaEmbedder("nomic-embed-text") for neural embeddings.
   • Some notebooks create files in their folder (chroma_db/, emb_cache/, page_*.txt, reports) — expected.

5. UNIT 10.21 — FASTAPI RAG SERVICE
   cd 21_Building_RAG_APIs_Using_FastAPI
   python 10.21_Building_RAG_APIs_Using_FastAPI_Classwork.py        → http://127.0.0.1:8000/docs
   python 10.21_Building_RAG_APIs_Using_FastAPI_Classwork.py test   → 9 built-in tests
   /ask uses Ollama when it is running, otherwise an extractive answer (field "mode" says which).
   Set RAG_EMBEDDER=ollama to index with nomic-embed-text.
