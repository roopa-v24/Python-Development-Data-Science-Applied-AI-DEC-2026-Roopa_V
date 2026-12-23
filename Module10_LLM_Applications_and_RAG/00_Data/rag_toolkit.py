"""
rag_toolkit.py — Upsynz Module 10: LLM Applications and RAG
The functions you build in Units 10.5–10.20, collected in one module so later notebooks and the
FastAPI app (10.21) can import them:   from rag_toolkit import *

Loading (10.5–10.7) · cleaning (10.8) · chunking (10.9–10.10) · embeddings (10.11–10.12)
ChromaDB (10.13–10.16) · RAG pipeline (10.17) · prompts (10.18) · Ollama (10.19) · grounding (10.20)
"""
import csv
import html
import re
from pathlib import Path

import numpy as np

# =============================================================== 10.5–10.7  loading
def load_pdf(path):
    """One record per page: {text, source, page}."""
    from pypdf import PdfReader
    reader = PdfReader(str(path))
    return [{"text": page.extract_text() or "", "source": Path(path).name, "page": i + 1}
            for i, page in enumerate(reader.pages)]


def load_docx(path):
    """Paragraphs plus tables (each table row as 'header: value' text)."""
    import docx
    d = docx.Document(str(path))
    parts = [p.text for p in d.paragraphs if p.text.strip()]
    for table in d.tables:
        rows = [[c.text.strip() for c in r.cells] for r in table.rows]
        header = rows[0]
        parts += [", ".join(f"{h}: {v}" for h, v in zip(header, r)) for r in rows[1:]]
    return [{"text": "\n".join(parts), "source": Path(path).name, "page": 1}]


def load_txt(path):
    return [{"text": Path(path).read_text(encoding="utf-8", errors="replace"), "source": Path(path).name, "page": 1}]


def row_to_sentence(r):
    return (f"Batch {r['batch_id']}: {r['mode']} batch at {r['location']}, starts {r['start_date']}, "
            f"timing {r['timing']}, fee Rs. {r['fee_inr']}, {r['seats']} seats.")


def load_csv(path):
    """Each row becomes a readable sentence so it can be retrieved with natural-language questions."""
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return [{"text": "\n".join(row_to_sentence(r) for r in rows), "source": Path(path).name, "page": 1}]


LOADERS = {".pdf": load_pdf, ".docx": load_docx, ".txt": load_txt, ".csv": load_csv}


def load_folder(folder, skip=("announcements_raw.txt",)):
    """Load every supported file in a folder (the raw announcements file is for cleaning practice only)."""
    records = []
    for path in sorted(Path(folder).iterdir()):
        loader = LOADERS.get(path.suffix.lower())
        if loader and path.name not in skip:
            records += loader(path)
    return records

# =============================================================== 10.8  cleaning
HEADER = re.compile(r"^Upsynz Student Handbook 2026 \|.*$", re.M)
PAGE = re.compile(r"^\s*Page \d+\s*$", re.M)


def clean_text(text):
    text = html.unescape(text)                                  # &nbsp; → space
    text = re.sub(r"<[^>]+>", " ", text)                        # strip HTML tags
    text = HEADER.sub("", text)                                 # running header
    text = PAGE.sub("", text)                                   # page numbers
    text = re.sub(r"(?<![.:!?])\n(?!\n)(?=[a-z0-9(])", " ", text)   # join lines broken mid-sentence
    text = re.sub(r"[ \t\u00a0]+", " ", text)                   # collapse spaces
    text = re.sub(r" *\n *", "\n", text)                        # trim around line breaks
    text = re.sub(r"\n\s*\n+", "\n\n", text)                    # at most one blank line
    return text.strip()

# =============================================================== 10.9–10.10  chunking
def chunk_fixed(text, size=400, overlap=50):
    assert 0 <= overlap < size
    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start:start + size].strip())
        if start + size >= len(text):
            break
        start += size - overlap
    return [c for c in chunks if c]


def split_sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", text) if s.strip()]


def chunk_sentences(text, max_chars=400, overlap_sentences=1):
    chunks, cur = [], []
    for s in split_sentences(text):
        if cur and len(" ".join(cur + [s])) > max_chars:
            chunks.append(" ".join(cur))
            cur = cur[-overlap_sentences:] if overlap_sentences else []
        cur.append(s)
    if cur:
        chunks.append(" ".join(cur))
    return chunks


def chunk_recursive(text, max_chars=400, overlap=50, seps=("\n\n", "\n", ". ", " ")):
    """Split on the largest natural boundary (paragraph, line, sentence, word) that keeps pieces small."""
    if len(text) <= max_chars:
        return [text.strip()] if text.strip() else []
    for sep in seps:
        if sep in text:
            out, cur = [], ""
            for part in text.split(sep):
                piece = (cur + sep + part) if cur else part
                if len(piece) <= max_chars:
                    cur = piece
                else:
                    if cur:
                        out.append(cur)
                    if len(part) <= max_chars:
                        cur = part
                    else:
                        out += chunk_recursive(part, max_chars, 0, seps[seps.index(sep) + 1:] or (" ",))
                        cur = ""
            if cur:
                out.append(cur)
            if overlap:
                out = [out[0]] + [out[i - 1][-overlap:] + " " + out[i] for i in range(1, len(out))]
            return [o.strip() for o in out if o.strip()]
    return chunk_fixed(text, max_chars, overlap)


def make_chunks(docs, method="recursive", size=400, overlap=50):
    """Clean and chunk records; every chunk keeps source/page and gets a deterministic id."""
    split = {"fixed": lambda t: chunk_fixed(t, size, overlap),
             "sentence": lambda t: chunk_sentences(t, size, 1 if overlap else 0),
             "recursive": lambda t: chunk_recursive(t, size, overlap)}[method]
    chunks = []
    for d in docs:
        for j, c in enumerate(split(clean_text(d["text"]))):
            chunks.append({"id": f"{d['source']}-p{d['page']}-c{j}", "text": c, "source": d["source"], "page": d["page"]})
    return chunks

# =============================================================== 10.11–10.12  embeddings
class OfflineEmbedder:
    """TF-IDF vectors, L2-normalised — runs anywhere without a model download.
    Same interface as OllamaEmbedder: fit(texts) then embed(texts)."""
    name = "offline-tfidf"

    def __init__(self):
        from sklearn.feature_extraction.text import TfidfVectorizer
        self.vec = TfidfVectorizer(stop_words="english", sublinear_tf=True, ngram_range=(1, 2))

    def fit(self, texts):
        self.vec.fit(texts)
        return self

    def embed(self, texts):
        X = self.vec.transform(texts).toarray()
        n = np.linalg.norm(X, axis=1, keepdims=True)
        return X / np.where(n == 0, 1, n)


class OllamaEmbedder:
    """Neural embeddings from a local Ollama model (default nomic-embed-text, 768 dimensions)."""
    def __init__(self, model="nomic-embed-text", batch=32):
        self.model, self.batch, self.name = model, batch, f"ollama-{model}"

    def fit(self, texts):          # nothing to learn — the model is pre-trained
        return self

    def embed(self, texts):
        import ollama
        vectors = []
        for i in range(0, len(texts), self.batch):
            vectors.extend(ollama.embed(model=self.model, input=list(texts[i:i + self.batch])).embeddings)
        V = np.array(vectors, dtype=np.float32)
        return V / np.linalg.norm(V, axis=1, keepdims=True)


def search(question, chunks, E, embedder, k=3):
    """Brute-force cosine search without a database (10.13)."""
    sims = E @ embedder.embed([question])[0]
    return [{**chunks[i], "similarity": float(sims[i])} for i in np.argsort(-sims)[:k]]

# =============================================================== 10.13–10.16  ChromaDB
def make_collection(name="upsynz_kb", path=None):
    """Fresh cosine-space collection; in memory unless a folder path is given."""
    import chromadb
    from chromadb.config import Settings
    settings = Settings(anonymized_telemetry=False)
    client = chromadb.PersistentClient(path=path, settings=settings) if path else chromadb.EphemeralClient(settings=settings)
    try:
        client.delete_collection(name)
    except Exception:
        pass
    return client.create_collection(name, configuration={"hnsw": {"space": "cosine"}}, embedding_function=None)

# =============================================================== 10.17  pipeline
class RAGPipeline:
    def __init__(self, folder, embedder, col):
        self.folder, self.embedder, self.col = folder, embedder, col

    def index(self, size=400, overlap=50):
        self.chunks = make_chunks(load_folder(self.folder), "recursive", size, overlap)
        texts = [c["text"] for c in self.chunks]
        E = self.embedder.fit(texts).embed(texts)
        self.col.upsert(ids=[c["id"] for c in self.chunks], embeddings=E.tolist(), documents=texts,
                        metadatas=[{"source": c["source"], "page": c["page"]} for c in self.chunks])
        return len(self.chunks)

    def retrieve(self, question, k=3, where=None):
        q = self.embedder.embed([question]).tolist()
        r = self.col.query(query_embeddings=q, n_results=k, where=where)
        return [{"text": d, **m, "similarity": 1 - dist}
                for d, m, dist in zip(r["documents"][0], r["metadatas"][0], r["distances"][0])]


def is_answer_sentence(s):
    s = s.strip()
    return len(s.split()) >= 6 and not s.endswith("?") and not s.startswith("Q:") and not s.isupper()


def extractive_answer(question, hits, embedder, threshold=0.20):
    """Offline baseline: the retrieved sentence that best matches the question, with its source — or a refusal."""
    if not hits or hits[0]["similarity"] < threshold:
        return "I could not find this in the knowledge base.", []
    sents = [(re.sub(r"^A:\s*", "", s), h) for h in hits for s in split_sentences(h["text"]) if is_answer_sentence(s)]
    if not sents:
        return "I could not find this in the knowledge base.", []
    S = embedder.embed([s for s, _ in sents])
    best = int(np.argmax(S @ embedder.embed([question])[0]))
    s, h = sents[best]
    return s, [f"{h['source']} (page {h['page']})"]

# =============================================================== 10.18  prompts
REFUSAL = "I don't know based on the documents."
SYSTEM = ("You are the Upsynz help-desk assistant. Answer ONLY from the numbered context. "
          f"If the answer is not in the context, reply: \"{REFUSAL}\" "
          "Cite sources like [1]. Keep answers under 4 sentences.")


def select_context(hits, min_sim=0.10, budget_chars=2000):
    chosen, used, seen = [], 0, set()
    for h in sorted(hits, key=lambda h: -h["similarity"]):
        key = h["text"][:80]
        if h["similarity"] < min_sim or key in seen or used + len(h["text"]) > budget_chars:
            continue
        chosen.append(h); seen.add(key); used += len(h["text"])
    return chosen


def build_messages(question, hits, system=SYSTEM):
    context = "\n\n".join(f"[{i}] ({h['source']}, page {h['page']})\n{h['text']}" for i, h in enumerate(hits, 1))
    return [{"role": "system", "content": system},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"}]

# =============================================================== 10.19  Ollama
def ollama_up(url="http://localhost:11434"):
    import requests
    try:
        return requests.get(f"{url}/api/version", timeout=2).ok
    except requests.exceptions.RequestException:
        return False


def generate_answer(question, hits, model="llama3.2"):
    import ollama
    reply = ollama.chat(model=model, messages=build_messages(question, hits),
                        options={"temperature": 0, "num_predict": 200})
    return reply.message.content.strip()


def ask_safe(rag, question, k=4, model="llama3.2"):
    """LLM answer when Ollama is running, extractive fallback otherwise. Sources always come from retrieval."""
    hits = rag.retrieve(question, k=k)
    if ollama_up():
        context = select_context(hits)
        if not context:
            return {"answer": REFUSAL, "sources": [], "mode": "llm"}
        return {"answer": generate_answer(question, context, model),
                "sources": [f"[{i}] {h['source']} p.{h['page']}" for i, h in enumerate(context, 1)], "mode": "llm"}
    text, src = extractive_answer(question, hits, rag.embedder)
    return {"answer": text, "sources": src, "mode": "extractive"}

# =============================================================== 10.20  grounding checks
def check_citations(answer, n_sources):
    cited = sorted({int(n) for n in re.findall(r"\[(\d+)\]", answer)})
    return {"cited": cited, "invalid": [n for n in cited if not 1 <= n <= n_sources], "has_citation": bool(cited)}


def numbers_grounded(answer, hits):
    context = " ".join(h["text"] for h in hits)
    nums = re.findall(r"\d+(?:[.,]\d+)?", re.sub(r"\[\d+\]", "", answer))
    return {"numbers": nums, "not_in_context": [n for n in nums if n not in context]}


def is_refusal(answer):
    a = answer.lower()
    return "don't know" in a or "could not find" in a or "not in the context" in a
