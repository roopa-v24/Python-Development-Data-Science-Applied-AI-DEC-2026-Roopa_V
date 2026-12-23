"""
Unit 11.20 — Integrating Agents with FastAPI
CLASSWORK (complete, commented agent web service)
Upsynz · An initiative by Xoptooz · Module 11: AI Agents and Workflow Automation · Week 11

What this file does
  • POST /chat               talk to the Upsynz learner-support agent (memory per thread_id)
  • GET  /approvals          list actions waiting for staff approval (emails)
  • POST /approvals/{id}     approve or reject a pending action
  • GET  /threads/{id}       conversation history of a thread
  • GET  /health             mode, model availability, tools
  Agent mode   (Ollama running): create_agent + ChatOllama(llama3.2) + checkpointer + approval middleware
  Workflow mode (no Ollama):     a deterministic router that calls the same tools — same response shape

How to run
  pip install fastapi uvicorn httpx langchain langchain-ollama langgraph pandas requests scikit-learn pypdf python-docx
  python 11.20_Integrating_Agents_with_FastAPI_Classwork.py        → http://127.0.0.1:8000/docs
  python 11.20_Integrating_Agents_with_FastAPI_Classwork.py test   → runs the built-in tests
Keep the 00_Data folder (with agent_toolkit.py) next to this file or one level above it.
"""
import re
import sys
import uuid
from contextlib import asynccontextmanager
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = next((p for p in [HERE / "00_Data", HERE.parent / "00_Data"] if p.exists()), None)
if DATA is None:
    sys.exit("00_Data folder not found — keep it next to this file or one level above.")
sys.path.insert(0, str(DATA))

from fastapi import FastAPI, HTTPException                                    # noqa: E402
from langchain_core.messages import AIMessage, HumanMessage                   # noqa: E402
from langgraph.types import Command                                           # noqa: E402
from pydantic import BaseModel, Field                                          # noqa: E402

from agent_toolkit import (LEARNERS, OUTBOX, certificate_status, check_seats,  # noqa: E402
                           get_learner, list_batches, ollama_up, search_policy, send_email)

TOOLS = [list_batches, check_seats, get_learner, certificate_status, search_policy, send_email]
SYSTEM = ("You are the Upsynz learner-support assistant. Use tools for any fact about batches, seats, learners or "
          "policies — never guess numbers. Learner emails can be found with get_learner. Emails need staff approval.")

# =============================================================================
# PART A — GUIDED EXAMPLE
# =============================================================================

# A1. Request / response models.
class ChatRequest(BaseModel):
    thread_id: str = Field(min_length=1, max_length=64, examples=["learner-1"])
    message: str = Field(min_length=2, max_length=1000, examples=["Is learner L003 eligible for the certificate?"])


class ChatResponse(BaseModel):
    thread_id: str
    reply: str
    tools_used: list[str]
    mode: str                                  # "agent" or "workflow"
    pending_approval: str | None = None


class Decision(BaseModel):
    approve: bool
    reason: str = ""


PENDING: dict = {}                             # approval_id -> {thread_id, tool, args, mode}
HISTORY: dict = {}                             # thread_id -> list of {"role", "content"}


# A2. Build the LLM agent once at startup (only if Ollama is available).
def build_agent():
    from langchain.agents import create_agent
    from langchain.agents.middleware import HumanInTheLoopMiddleware
    from langchain_ollama import ChatOllama
    from langgraph.checkpoint.memory import InMemorySaver
    return create_agent(ChatOllama(model="llama3.2", temperature=0), TOOLS, system_prompt=SYSTEM,
                        checkpointer=InMemorySaver(),
                        middleware=[HumanInTheLoopMiddleware(interrupt_on={"send_email": True})])


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.agent = build_agent() if ollama_up() else None
    print("Agent mode" if app.state.agent else "Workflow mode (Ollama not running)")
    yield


app = FastAPI(title="Upsynz Agent API", version="1.0", lifespan=lifespan)


def remember(thread_id, role, content):
    HISTORY.setdefault(thread_id, []).append({"role": role, "content": content})


# A3. Workflow mode: deterministic routing to the same tools.
def workflow_reply(req: ChatRequest) -> ChatResponse:
    text = req.message
    low = text.lower()
    learner = re.search(r"\bL\d{3}\b", text, re.I)
    batch = re.search(r"\bB-\d{4}-[A-Z]{3}-[A-Z]{2}\b", text, re.I)
    if learner:
        lid = learner.group(0).upper()
        status = certificate_status.invoke({"learner_id": lid})
        if "email" in low:
            row = LEARNERS[LEARNERS["learner_id"] == lid]
            if row.empty:
                return ChatResponse(thread_id=req.thread_id, reply=status, tools_used=["certificate_status"], mode="workflow")
            aid = uuid.uuid4().hex[:8]
            PENDING[aid] = {"thread_id": req.thread_id, "tool": "send_email", "mode": "workflow",
                            "args": {"to": row.iloc[0]["email"], "subject": "Your Upsynz progress", "body": status}}
            reply = f"I've drafted an email to {row.iloc[0]['email']}. It needs staff approval (id {aid})."
            return ChatResponse(thread_id=req.thread_id, reply=reply, tools_used=["certificate_status"],
                                mode="workflow", pending_approval=aid)
        return ChatResponse(thread_id=req.thread_id, reply=status, tools_used=["certificate_status"], mode="workflow")
    if batch:
        return ChatResponse(thread_id=req.thread_id, reply=check_seats.invoke({"batch_id": batch.group(0)}),
                            tools_used=["check_seats"], mode="workflow")
    if any(w in low for w in ("batch", "seat", "fee", "start")):
        mode = "online" if "online" in low else "offline" if "offline" in low else "any"
        return ChatResponse(thread_id=req.thread_id, reply=list_batches.invoke({"mode": mode}),
                            tools_used=["list_batches"], mode="workflow")
    result = search_policy.invoke({"query": text})
    return ChatResponse(thread_id=req.thread_id, reply=best_sentence(text, result),
                        tools_used=["search_policy"], mode="workflow")


STOP = {"what", "is", "the", "a", "an", "of", "to", "for", "do", "i", "my", "can", "how", "in", "on", "at", "and", "are"}


def best_sentence(question, passages):
    """Pick the sentence (with its source) that shares the most words with the question."""
    q = set(re.findall(r"[a-z]+", question.lower())) - STOP
    best, best_score = passages[:300], -1
    for block in passages.split("\n\n"):
        source = block.split("]")[0] + "]" if block.startswith("[") else ""
        for sent in re.split(r"(?<=[.!?])\s+", block.split("]", 1)[-1]):
            sent = re.sub(r"^\s*A:\s*", "", sent.strip())
            if sent.endswith("?") or sent.startswith("Q:"):
                continue                                   # skip the FAQ's own questions
            score = len(q & set(re.findall(r"[a-z]+", sent.lower())))
            if score > best_score and len(sent.split()) >= 5:
                best, best_score = f"{sent.strip()} {source}", score
    return best


# A4. Agent mode: the LLM decides; approvals surface as pending items.
def agent_reply(req: ChatRequest) -> ChatResponse:
    config = {"configurable": {"thread_id": req.thread_id}, "recursion_limit": 12}
    before = len(app.state.agent.get_state(config).values.get("messages", []))
    out = app.state.agent.invoke({"messages": [HumanMessage(req.message)]}, config)
    new = out["messages"][before:]
    used = [c["name"] for m in new if isinstance(m, AIMessage) for c in m.tool_calls]
    if "__interrupt__" in out:
        action = out["__interrupt__"][0].value["action_requests"][0]
        aid = uuid.uuid4().hex[:8]
        PENDING[aid] = {"thread_id": req.thread_id, "tool": action["name"], "args": action["args"], "mode": "agent"}
        return ChatResponse(thread_id=req.thread_id, reply=f"Proposed {action['name']} — waiting for staff approval (id {aid}).",
                            tools_used=used, mode="agent", pending_approval=aid)
    return ChatResponse(thread_id=req.thread_id, reply=out["messages"][-1].content, tools_used=used, mode="agent")


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    remember(req.thread_id, "user", req.message)
    resp = agent_reply(req) if app.state.agent else workflow_reply(req)
    remember(req.thread_id, "assistant", resp.reply)
    return resp


# A5. Approvals.
@app.get("/approvals")
def approvals():
    return [{"id": k, **v} for k, v in PENDING.items()]


@app.post("/approvals/{approval_id}")
def decide(approval_id: str, d: Decision):
    item = PENDING.pop(approval_id, None)
    if item is None:
        raise HTTPException(404, "No such pending approval")
    if item["mode"] == "agent":
        decision = {"type": "approve"} if d.approve else {"type": "reject", "message": d.reason or "Rejected by staff."}
        app.state.agent.invoke(Command(resume={"decisions": [decision]}),
                               {"configurable": {"thread_id": item["thread_id"]}, "recursion_limit": 12})
    elif d.approve:
        send_email.invoke(item["args"])
    status = "sent" if d.approve else "rejected"
    remember(item["thread_id"], "system", f"approval {approval_id}: {status}")
    return {"id": approval_id, "status": status, "outbox_size": len(OUTBOX)}


# A6. History and health.
@app.get("/threads/{thread_id}")
def thread(thread_id: str):
    if thread_id not in HISTORY:
        raise HTTPException(404, "Unknown thread")
    return {"thread_id": thread_id, "messages": HISTORY[thread_id]}


@app.get("/health")
def health():
    return {"status": "ok", "mode": "agent" if app.state.agent else "workflow",
            "llm_available": ollama_up(), "tools": [t.name for t in TOOLS], "pending": len(PENDING)}


# =============================================================================
# PART B — TESTS (python this_file.py test)
# =============================================================================
def run_tests():
    from fastapi.testclient import TestClient
    n = 0
    with TestClient(app) as c:
        h = c.get("/health").json(); assert h["status"] == "ok"; n += 1
        print("✓ /health", h["mode"], h["tools"])
        mode = h["mode"]

        r = c.post("/chat", json={"thread_id": "t1", "message": "Is learner L003 eligible for the certificate?"}).json()
        assert r["mode"] == mode
        if mode == "workflow":
            assert "69%" in r["reply"] and r["tools_used"] == ["certificate_status"]
        n += 1; print(f"✓ /chat eligibility [{mode}] →", r["reply"][:80], r["tools_used"])

        r = c.post("/chat", json={"thread_id": "t1", "message": "Seats left in B-2701-CHN-WD?"}).json()
        if mode == "workflow":
            assert "22 of 30" in r["reply"]
        n += 1; print("✓ /chat seats →", r["reply"][:60])

        r = c.post("/chat", json={"thread_id": "t2", "message": "What is the refund policy?"}).json()
        n += 1; print("✓ /chat policy →", r["reply"][:70].replace("\n", " "), r["tools_used"])

        before = len(OUTBOX)
        r = c.post("/chat", json={"thread_id": "t3", "message": "Email L003 about attendance"}).json()
        aid = r["pending_approval"]; assert aid and any(a["id"] == aid for a in c.get("/approvals").json()); n += 1
        print("✓ email proposal is pending →", aid)
        d = c.post(f"/approvals/{aid}", json={"approve": False, "reason": "Wait for week 6 review"}).json()
        assert d["status"] == "rejected" and len(OUTBOX) == before; n += 1
        print("✓ rejected → outbox unchanged")

        r = c.post("/chat", json={"thread_id": "t4", "message": "Please email L010 an update"}).json()
        d = c.post(f"/approvals/{r['pending_approval']}", json={"approve": True}).json()
        assert d["status"] == "sent"; n += 1
        print("✓ approved → status sent, outbox", d["outbox_size"])

        assert c.post("/approvals/doesnotexist", json={"approve": True}).status_code == 404; n += 1
        assert c.post("/chat", json={"thread_id": "t1", "message": "x"}).status_code == 422; n += 1
        print("✓ 404 for unknown approval, 422 for invalid input")

        hist = c.get("/threads/t1").json()["messages"]
        assert len(hist) == 4; n += 1
        print("✓ thread t1 history:", len(hist), "messages")
    print(f"\nAll {n} tests passed ({mode} mode).")


# =============================================================================
# PART C — QUICK CHECK
# =============================================================================
# Q1. Why does every response include "mode"?     Clients and logs can see how the reply was produced.
# Q2. What does thread_id give the user?          Separate memory per conversation.
# Q3. Why are emails "pending"?                   Risky actions need a staff decision (human-in-the-loop).
# Q4. What happens when Ollama is down?           The workflow router answers with the same tools.
# Q5. Name two production additions.              Authentication, persistent checkpointer, logging, rate limits.
#
# SUMMARY
#   • FastAPI serves the agent with validated requests and a stable response shape.
#   • thread_id = memory; /approvals = human-in-the-loop over HTTP.
#   • A deterministic workflow keeps the service useful without an LLM.
# © 2026 Upsynz. All rights reserved.

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        run_tests()
    else:
        import uvicorn
        uvicorn.run(app, host="127.0.0.1", port=8000)
