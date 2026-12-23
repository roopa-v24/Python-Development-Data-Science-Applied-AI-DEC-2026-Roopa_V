"""
agent_toolkit.py — Upsynz Module 11: AI Agents and Workflow Automation
Shared data, tools and test helpers used by the Module 11 notebooks and the FastAPI app (11.20).

    from agent_toolkit import *

Tools (LangChain @tool functions):  list_batches, check_seats, get_learner, certificate_status,
                                     calculate, search_policy, create_ticket, send_email
Helpers: ScriptedChatModel (a test double for LLMs), classify_ticket_rules, ollama_up, OUTBOX, TICKETS
All data is fictional sample data written for the course.
"""
import ast
import operator
import re
from pathlib import Path
from typing import Literal

import pandas as pd
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage
from langchain_core.outputs import ChatGeneration, ChatResult
from langchain_core.tools import tool

HERE = Path(__file__).resolve().parent
KB = HERE / "knowledge_base"
BATCHES = pd.read_csv(KB / "Batches_and_Fees.csv")
LEARNERS = pd.read_csv(HERE / "learners.csv")
TICKET_DATA = pd.read_csv(HERE / "support_tickets.csv")
BOOKED = {"B-2611-CHN-WD": 30, "B-2611-ONL-WD": 41, "B-2612-CHN-WE": 19, "B-2612-ONL-WE": 52,
          "B-2701-CHN-WD": 8, "B-2701-ONL-WE": 15}      # simulated bookings
OUTBOX: list = []        # emails "sent" by the send_email tool
TICKETS: list = []       # tickets created by the create_ticket tool

# ======================================================================= tools
@tool
def list_batches(mode: Literal["online", "offline", "any"] = "any") -> str:
    """List upcoming Upsynz batches with start date, timing and fee. mode: 'online', 'offline' or 'any'."""
    df = BATCHES if mode == "any" else BATCHES[BATCHES["mode"] == mode]
    return "\n".join(f"{r.batch_id}: {r.mode}, {r.location}, starts {r.start_date}, {r.timing}, Rs. {r.fee_inr:,}"
                     for r in df.itertuples()) or "No batches found."


@tool
def check_seats(batch_id: str) -> str:
    """Return how many seats are left in a batch, e.g. batch_id='B-2701-CHN-WD'."""
    row = BATCHES[BATCHES["batch_id"] == batch_id.strip().upper()]
    if row.empty:
        return f"Unknown batch id: {batch_id}. Use list_batches to see valid ids."
    total = int(row.iloc[0]["seats"]); left = total - BOOKED.get(row.iloc[0]["batch_id"], 0)
    return f"{row.iloc[0]['batch_id']}: {left} of {total} seats left."


@tool
def get_learner(learner_id: str) -> str:
    """Look up a learner's batch, attendance and score by id, e.g. 'L003'."""
    row = LEARNERS[LEARNERS["learner_id"] == learner_id.strip().upper()]
    if row.empty:
        return f"No learner with id {learner_id}."
    r = row.iloc[0]
    return f"{r.learner_id} {r['name']}: batch {r.batch_id}, attendance {r.attendance_pct}%, score {r.score_pct}%."


@tool
def certificate_status(learner_id: str) -> str:
    """Apply the handbook rules (75% attendance, 60% pass, 85% distinction) and placement rules (80% attendance, 70% score)."""
    row = LEARNERS[LEARNERS["learner_id"] == learner_id.strip().upper()]
    if row.empty:
        return f"No learner with id {learner_id}."
    r = row.iloc[0]
    if r.attendance_pct < 75:
        cert = f"not eligible yet: attendance {r.attendance_pct}% is below 75%"
    elif r.score_pct < 60:
        cert = f"not passing yet: score {r.score_pct}% is below 60%"
    else:
        cert = "Certificate with Distinction" if r.score_pct >= 85 else "Certificate of Completion"
    placement = "eligible" if r.attendance_pct >= 80 and r.score_pct >= 70 else "not eligible"
    return f"{r.learner_id} {r['name']}: certificate — {cert}; placement support — {placement}."


_OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv,
        ast.Pow: operator.pow, ast.Mod: operator.mod, ast.USub: operator.neg}


def _safe_eval(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in _OPS:
        return _OPS[type(node.op)](_safe_eval(node.left), _safe_eval(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in _OPS:
        return _OPS[type(node.op)](_safe_eval(node.operand))
    raise ValueError("only numbers and + - * / ** % are allowed")


@tool
def calculate(expression: str) -> str:
    """Safely evaluate an arithmetic expression such as '42000 * 3 / 2'. No variables or functions."""
    try:
        value = _safe_eval(ast.parse(expression, mode="eval").body)
        return f"{expression} = {round(value, 4)}"
    except Exception as e:                      # return errors as text so the agent can recover
        return f"Error: {e}"


_POLICY = {}


@tool
def search_policy(query: str) -> str:
    """Search the Upsynz handbook, FAQ, placement policy and syllabus. Returns the top 2 passages with sources."""
    if not _POLICY:
        import sys
        sys.path.insert(0, str(HERE))
        from rag_toolkit import OfflineEmbedder, load_folder, make_chunks
        chunks = make_chunks(load_folder(KB))
        emb = OfflineEmbedder().fit([c["text"] for c in chunks])
        _POLICY.update(chunks=chunks, emb=emb, E=emb.embed([c["text"] for c in chunks]))
    sims = _POLICY["E"] @ _POLICY["emb"].embed([query])[0]
    top = sims.argsort()[::-1][:2]
    return "\n\n".join(f"[{_POLICY['chunks'][i]['source']} p.{_POLICY['chunks'][i]['page']}] {_POLICY['chunks'][i]['text'][:400]}"
                       for i in top)


@tool
def create_ticket(category: Literal["fees", "attendance", "technical", "placement", "batch", "other"], summary: str) -> str:
    """Create a support ticket for the human support team. Returns the new ticket id."""
    tid = f"NEW-{len(TICKETS) + 1:03d}"
    TICKETS.append({"id": tid, "category": category, "summary": summary})
    return f"Created ticket {tid} ({category}): {summary}"


@tool
def send_email(to: str, subject: str, body: str) -> str:
    """Send an email to a learner. (Simulated: the message is stored in OUTBOX.) Requires human approval in workflows."""
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[a-z]{2,}", to):
        return f"Error: invalid email address {to!r}"
    OUTBOX.append({"to": to, "subject": subject, "body": body})
    return f"Email queued to {to} (outbox size {len(OUTBOX)})."


ALL_TOOLS = [list_batches, check_seats, get_learner, certificate_status, calculate, search_policy, create_ticket, send_email]

# ======================================================================= helpers
class ScriptedChatModel(BaseChatModel):
    """A test double for chat models: returns pre-written AIMessages in order (tool calls included).
    Used to run and unit-test agents without an LLM. Real agents use ChatOllama instead."""
    responses: list
    i: int = 0

    @property
    def _llm_type(self) -> str:
        return "scripted"

    def bind_tools(self, tools, **kwargs):
        return self

    def _generate(self, messages, stop=None, run_manager=None, **kwargs):
        # Return a fresh copy each time (new message id and tool-call ids), like a real model would.
        msg = self.responses[self.i % len(self.responses)].model_copy(deep=True)
        msg.id = None
        for tc in getattr(msg, "tool_calls", None) or []:
            tc["id"] = f"{tc.get('id') or 'call'}_{self.i}"
        self.i += 1
        return ChatResult(generations=[ChatGeneration(message=msg)])


def tool_call(name, args, call_id=None):
    """Build an AIMessage that asks to call one tool — handy for ScriptedChatModel scripts."""
    return AIMessage(content="", tool_calls=[{"name": name, "args": args, "id": call_id or f"call_{name}"}])


KEYWORDS = {
    "fees": ["fee", "refund", "instalment", "invoice", "discount", "paid", "payment", "gst", "cost", "much is"],
    "attendance": ["attendance", "absent", "missed", "recording"],
    "technical": ["ollama", "jupyter", "pip", "install", "log in", "login", "password", "vs code", "error", "kernel"],
    "placement": ["placement", "interview", "resume", "companies", "hire", "eligible"],
    "batch": ["batch", "seats", "switch", "change from", "start"],
}


def classify_ticket_rules(text: str) -> str:
    """Keyword baseline router: first category whose keywords appear, else 'other'."""
    t = text.lower()
    for cat, words in KEYWORDS.items():
        if any(w in t for w in words):
            return cat
    return "other"


def ollama_up(url="http://localhost:11434") -> bool:
    import requests
    try:
        return requests.get(f"{url}/api/version", timeout=2).ok
    except requests.exceptions.RequestException:
        return False
