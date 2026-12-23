"""
Unit 11.20 — Integrating Agents with FastAPI
ASSIGNMENT
Upsynz · An initiative by Xoptooz · Module 11: AI Agents and Workflow Automation · Week 11

Name: ______________________   Roll No.: __________   Date: __________

Instructions
  • Answer Section A in the comment lines below each question.
  • Build Sections B and C in this file. Run the server:  python 11.20_Integrating_Agents_with_FastAPI_Assignment.py
    and your tests:                                       python 11.20_Integrating_Agents_with_FastAPI_Assignment.py test
  • Keep the 00_Data folder (with agent_toolkit.py) next to this file or one level above it.
  • Submit this file plus screenshots of /docs and your passing tests.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = next((p for p in [HERE / "00_Data", HERE.parent / "00_Data"] if p.exists()), None)
sys.path.insert(0, str(DATA))

from fastapi import FastAPI                                                     # noqa: E402
from agent_toolkit import (list_batches, check_seats, get_learner, certificate_status,  # noqa: E402,F401
                           search_policy, create_ticket, send_email, ollama_up, OUTBOX, TICKETS)

app = FastAPI(title="My Agent API")


@app.get("/health")
def health():
    return {"status": "ok"}        # B1: also report the mode ("agent"/"workflow") and the tool names

# ============================================================================
# SECTION A — CONCEPT QUESTIONS (answer in comments)
# ============================================================================
# A1. Why should an agent API keep conversations separate with a thread_id?
# Your answer:
#
# A2. Which tools in agent_toolkit should require staff approval, and why?
# Your answer:
#
# A3. Why is it useful to provide a deterministic workflow mode when no LLM is available?
# Your answer:
#
# A4. What information should every /chat response contain? Why?
# Your answer:
#
# A5. Name four things you would add before putting this API in front of real learners.
# Your answer:
#
# A6. How would you test the agent's behaviour without running an LLM?
# Your answer:
#

# ============================================================================
# SECTION B — BUILD THE API (write your code below each task)
# ============================================================================
# B1. Pydantic models: ChatRequest(thread_id, message), ChatResponse(thread_id, reply, tools_used, mode, pending_approval).
# B2. Build a create_agent (ChatOllama llama3.2 + tools + InMemorySaver + HumanInTheLoopMiddleware on send_email)
#     in a lifespan handler — only when Ollama is running.
# B3. POST /chat: agent mode when available; otherwise a workflow router with at least four intents
#     (learner status, seats, batches, policy).
# B4. Emails become pending approvals: GET /approvals lists them; POST /approvals/{id} approves or rejects.
# B5. Add POST /tickets that uses create_ticket and GET /tickets that lists created tickets.
# B6. GET /threads/{id} returns the conversation history; 404 for unknown threads.
# B7. Return 422 for invalid input and 404 for unknown approval ids.
# B8. Write at least eight TestClient tests in run_tests().

# ============================================================================
# SECTION C — CHALLENGE
# ============================================================================
# C1. Add a simple API-key check (header X-Staff-Key) to the /approvals endpoints only, and an audit log
#     (GET /audit) recording every decision with time, approval id and staff decision. Test both.

# ============================================================================
# © 2026 Upsynz. All rights reserved.

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        print("Write run_tests() in Section B8 and call it here.")
    else:
        import uvicorn
        uvicorn.run(app, host="127.0.0.1", port=8000)
