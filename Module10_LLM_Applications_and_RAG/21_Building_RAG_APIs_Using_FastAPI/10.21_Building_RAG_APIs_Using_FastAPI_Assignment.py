"""
Unit 10.21 — Building RAG APIs using FastAPI
ASSIGNMENT
Upsynz · An initiative by Xoptooz · Module 10: LLM Applications and Retrieval-Augmented Generation · Week 10

Name: ______________________   Roll No.: __________   Date: __________

Instructions
  • Answer Section A in the comment lines below each question.
  • Build Sections B and C in this file. Run the server with:   python 10.21_Building_RAG_APIs_Using_FastAPI_Assignment.py
    and your tests with:                                         python 10.21_Building_RAG_APIs_Using_FastAPI_Assignment.py test
  • Keep the 00_Data folder (with rag_toolkit.py) next to this file or one level above it.
  • Submit this file and screenshots of /docs and of your passing tests.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = next((p for p in [HERE / "00_Data", HERE.parent / "00_Data"] if p.exists()), None)
sys.path.insert(0, str(DATA))

from fastapi import FastAPI                                  # noqa: E402
from rag_toolkit import (OfflineEmbedder, RAGPipeline, make_collection,   # noqa: E402,F401
                         extractive_answer, generate_answer, select_context, ollama_up, is_refusal)

app = FastAPI(title="My RAG API")


@app.get("/health")
def health():
    return {"status": "ok"}       # B1: also return the number of indexed chunks

# ============================================================================
# SECTION A — CONCEPT QUESTIONS (answer in comments)
# ============================================================================
# A1. Why should the index be built at startup instead of on every request?
# Your answer:
#
# A2. What does Pydantic validation give you in a FastAPI app?
# Your answer:
#
# A3. Why must sources come from the retrieved chunks rather than the LLM's text?
# Your answer:
#
# A4. What should the API return when Ollama is not running? Why?
# Your answer:
#
# A5. Name three security measures for a RAG API used by real users.
# Your answer:
#
# A6. When would you call a /reindex endpoint?
# Your answer:
#

# ============================================================================
# SECTION B — BUILD THE API (write your code below each task)
# ============================================================================
# B1. Build the RAG pipeline in a lifespan handler and store it on app.state.
# B2. POST /search with a Pydantic model (query, k between 1 and 10, optional source filter).
# B3. POST /ask returning answer, sources (file, page, similarity), mode ("llm" or "extractive") and refused.
# B4. GET /sources listing each document and its number of chunks.
# B5. POST /reindex that rebuilds the index.
# B6. Return 404 for an unknown source filter and 422 for invalid input.
# B7. Add a GET /stats endpoint that counts questions asked and refusals since startup.
# B8. Write at least six TestClient tests in a run_tests() function and call it when "test" is passed.

# ============================================================================
# SECTION C — CHALLENGE
# ============================================================================
# C1. Add POST /upload that accepts a .txt file (UploadFile), saves it into a copy of the knowledge base,
#     indexes only that file's chunks (upsert) and makes them searchable immediately. Test it.

# ============================================================================
# © 2026 Upsynz. All rights reserved.

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        print("Write run_tests() in Section B8 and call it here.")
    else:
        import uvicorn
        uvicorn.run(app, host="127.0.0.1", port=8000)
