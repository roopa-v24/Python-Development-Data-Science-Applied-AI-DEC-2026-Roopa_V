"""
Unit 10.21 — Building RAG APIs using FastAPI
CLASSWORK (complete, commented RAG web service)
Upsynz · An initiative by Xoptooz · Module 10: LLM Applications and Retrieval-Augmented Generation · Week 10

What this file does
  • Indexes the Upsynz knowledge base (00_Data/knowledge_base) into ChromaDB when the server starts
  • Exposes   GET /health   GET /sources   POST /search   POST /ask   POST /reindex
  • /ask uses Ollama (llama3.2) when it is running, otherwise an extractive answer — same response shape

How to run
  pip install fastapi uvicorn chromadb pypdf python-docx scikit-learn ollama requests httpx
  python 10.21_Building_RAG_APIs_Using_FastAPI_Classwork.py          → server at http://127.0.0.1:8000/docs
  python 10.21_Building_RAG_APIs_Using_FastAPI_Classwork.py test     → runs the built-in tests
  Optional: set RAG_EMBEDDER=ollama to use nomic-embed-text embeddings (needs Ollama + the model).

Keep the 00_Data folder (with rag_toolkit.py) next to this file or one level above it.
"""
import os
import sys
import time
from contextlib import asynccontextmanager
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = next((p for p in [HERE / "00_Data", HERE.parent / "00_Data"] if p.exists()), None)
if DATA is None:
    sys.exit("00_Data folder not found — keep it next to this file or one level above.")
sys.path.insert(0, str(DATA))

from fastapi import FastAPI, HTTPException                     # noqa: E402
from pydantic import BaseModel, Field                           # noqa: E402

from rag_toolkit import (REFUSAL, OfflineEmbedder, OllamaEmbedder, RAGPipeline,  # noqa: E402
                         extractive_answer, generate_answer, is_refusal, make_collection,
                         ollama_up, select_context)

KB_FOLDER = DATA / "knowledge_base"
LLM_MODEL = os.environ.get("RAG_LLM", "llama3.2")

# =============================================================================
# PART A — GUIDED EXAMPLE
# =============================================================================

# A1. Request and response models: validation + automatic documentation.
class AskRequest(BaseModel):
    question: str = Field(min_length=3, max_length=500, examples=["How much RAM is recommended for Modules 9 and 10?"])
    k: int = Field(default=4, ge=1, le=10)


class SearchRequest(BaseModel):
    query: str = Field(min_length=2, max_length=500)
    k: int = Field(default=3, ge=1, le=10)
    source: str | None = Field(default=None, description="Only search this file, e.g. FAQ.txt")


class Source(BaseModel):
    ref: int
    source: str
    page: int
    similarity: float


class SearchHit(Source):
    text: str


class AskResponse(BaseModel):
    answer: str
    sources: list[Source]
    mode: str                      # "llm" or "extractive"
    refused: bool
    seconds: float


# A2. Build the index once, when the server starts.
def build_pipeline():
    embedder = OllamaEmbedder("nomic-embed-text") if os.environ.get("RAG_EMBEDDER") == "ollama" else OfflineEmbedder()
    rag = RAGPipeline(KB_FOLDER, embedder, make_collection("upsynz_kb_api"))
    n = rag.index(size=400, overlap=50)
    return rag, n


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.rag, app.state.n_chunks = build_pipeline()
    print(f"Indexed {app.state.n_chunks} chunks from {KB_FOLDER.name}")
    yield


app = FastAPI(title="Upsynz RAG API", version="1.0", lifespan=lifespan,
              description="Ask questions about the Upsynz knowledge base. Answers include their sources.")


def to_sources(hits):
    return [Source(ref=i, source=h["source"], page=h["page"], similarity=round(h["similarity"], 3))
            for i, h in enumerate(hits, 1)]


# A3. Health and sources.
@app.get("/health")
def health():
    return {"status": "ok", "chunks": app.state.n_chunks, "llm_available": ollama_up(),
            "embedder": type(app.state.rag.embedder).__name__}


@app.get("/sources")
def sources():
    metas = app.state.rag.col.get(include=["metadatas"])["metadatas"]
    counts = {}
    for m in metas:
        counts[m["source"]] = counts.get(m["source"], 0) + 1
    return {"documents": [{"source": s, "chunks": n} for s, n in sorted(counts.items())]}


# A4. Search: retrieval only (useful for debugging and for other apps).
@app.post("/search", response_model=list[SearchHit])
def search(req: SearchRequest):
    where = {"source": req.source} if req.source else None
    if req.source and req.source not in {d["source"] for d in sources()["documents"]}:
        raise HTTPException(status_code=404, detail=f"Unknown source: {req.source}")
    hits = app.state.rag.retrieve(req.query, k=req.k, where=where)
    return [SearchHit(ref=i, source=h["source"], page=h["page"], similarity=round(h["similarity"], 3), text=h["text"])
            for i, h in enumerate(hits, 1)]


# A5. Ask: retrieve → LLM (or extractive fallback) → answer + sources.
@app.post("/ask", response_model=AskResponse)
def ask(req: AskRequest):
    t = time.perf_counter()
    rag = app.state.rag
    hits = rag.retrieve(req.question, k=req.k)
    if ollama_up():
        context = select_context(hits)
        answer = generate_answer(req.question, context, LLM_MODEL) if context else REFUSAL
        mode, used = "llm", context
    else:
        answer, cited = extractive_answer(req.question, hits, rag.embedder)
        mode, used = "extractive", ([] if is_refusal(answer) else [h for h in hits if f"{h['source']} (page {h['page']})" in cited])
    return AskResponse(answer=answer, sources=to_sources(used), mode=mode,
                       refused=is_refusal(answer), seconds=round(time.perf_counter() - t, 3))


# A6. Re-index after documents change.
@app.post("/reindex")
def reindex():
    app.state.rag, app.state.n_chunks = build_pipeline()
    return {"status": "reindexed", "chunks": app.state.n_chunks}


# =============================================================================
# PART B — TESTS (run: python this_file.py test)
# =============================================================================
def run_tests():
    from fastapi.testclient import TestClient
    passed = 0
    with TestClient(app) as client:                      # runs the lifespan (indexing)
        h = client.get("/health").json()
        assert h["status"] == "ok" and h["chunks"] > 0; passed += 1
        print("✓ /health", h)

        docs = client.get("/sources").json()["documents"]
        assert {d["source"] for d in docs} >= {"Student_Handbook.pdf", "FAQ.txt", "Placement_Policy.docx"}; passed += 1
        print("✓ /sources", [d["source"] for d in docs])

        r = client.post("/search", json={"query": "refund", "k": 2, "source": "FAQ.txt"})
        assert r.status_code == 200 and all(x["source"] == "FAQ.txt" for x in r.json()); passed += 1
        print("✓ /search with source filter →", [x["source"] for x in r.json()])

        assert client.post("/search", json={"query": "refund", "source": "nope.pdf"}).status_code == 404; passed += 1
        print("✓ /search unknown source → 404")

        r = client.post("/ask", json={"question": "How much RAM is recommended for Modules 9 and 10?"}).json()
        assert any(s["source"] == "Student_Handbook.pdf" and s["page"] == 3 for s in r["sources"]); passed += 1
        if r["mode"] == "extractive":
            assert "16 GB" in r["answer"]
        print(f"✓ /ask [{r['mode']}] →", r["answer"][:90], r["sources"][:1])

        r = client.post("/ask", json={"question": "Who is the CEO of Upsynz?"}).json()
        if r["mode"] == "extractive":
            assert r["refused"] and r["sources"] == []
        passed += 1
        print(f"✓ /ask unanswerable [{r['mode']}] → refused={r['refused']}")

        assert client.post("/ask", json={"question": "hi"}).status_code == 422; passed += 1
        assert client.post("/ask", json={"question": "What is the refund policy?", "k": 50}).status_code == 422; passed += 1
        print("✓ validation errors → 422")

        r = client.post("/reindex").json()
        assert r["chunks"] == h["chunks"]; passed += 1
        print("✓ /reindex", r)
    print(f"\nAll {passed} tests passed.")


# =============================================================================
# PART C — QUICK CHECK
# =============================================================================
# Q1. Why build the index in the lifespan handler?   It runs once at startup, not on every request.
# Q2. Why is the response shape the same in both modes?   Clients don't need to know how the answer was made.
# Q3. Where do the sources come from?   The retrieved chunks' metadata — never the LLM.
# Q4. What does a 422 response mean?   The request failed Pydantic validation.
# Q5. When should /reindex be called?   After documents in the knowledge base change.
#
# SUMMARY
#   • FastAPI + Pydantic turn the RAG pipeline into a validated web service.
#   • Index at startup; retrieve per request; generate with Ollama or fall back.
#   • Always return sources and the answering mode; test with TestClient.
# © 2026 Upsynz. All rights reserved.

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        run_tests()
    else:
        import uvicorn
        uvicorn.run(app, host="127.0.0.1", port=8000)
