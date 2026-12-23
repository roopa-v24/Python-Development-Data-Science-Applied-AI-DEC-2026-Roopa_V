UPSYNZ · MODULE 11 · AI AGENTS AND WORKFLOW AUTOMATION — HOW TO USE THE FILES
=============================================================================

1. PYTHON SETUP
   python -m venv .venv
   .venv\Scripts\activate              (macOS/Linux: source .venv/bin/activate)
   pip install -r 00_Setup/requirements.txt
   Built and tested with langchain 1.5, langchain-core 1.8, langchain-ollama 1.1, langgraph 1.2.
   LangChain/LangGraph change quickly — if an import fails, check the docs for your installed version.

2. OLLAMA (for cells marked "RUN ON YOUR MACHINE" and agent mode in the 11.20 API)
   Install from https://ollama.com/download, then:   ollama pull llama3.2
   llama3.2 supports tool calling; small models sometimes pick the wrong tool — that's part of the lessons.

3. 00_Data (fictional sample data written for the course)
   agent_toolkit.py      tools (list_batches, check_seats, get_learner, certificate_status, calculate,
                         search_policy, create_ticket, send_email), ScriptedChatModel, keyword router
   learners.csv          30 learners: batch, attendance %, score %, email
   support_tickets.csv   30 labelled support tickets (fees, attendance, technical, placement, batch, other)
   batch_api.py          a small FastAPI "booking system" used in Unit 11.10 (python batch_api.py → port 8001)
   knowledge_base/, rag_toolkit.py   Module 10 documents and retrieval, used by search_policy
   send_email is simulated: messages go to the OUTBOX list, nothing is really emailed.

4. NOTEBOOKS (11.1–11.19)
   • Every executed cell uses real LangChain/LangGraph code and real tools. Where an LLM decision is
     needed offline, they use ScriptedChatModel — a test double whose replies (including tool calls) are
     written in advance, which is how agents are unit-tested (Unit 11.19).
   • Cells headed "▶ RUN ON YOUR MACHINE" use ChatOllama(llama3.2); they were not executed (no outputs).
     Their code was tested against a simulated Ollama server that follows the Ollama API, including tool
     calls and structured output — real model decisions will vary.
   • Unit 11.10 starts batch_api.py in a background thread inside the notebook.

5. UNIT 11.20 — FASTAPI AGENT SERVICE
   cd 20_Integrating_Agents_with_FastAPI
   python 11.20_Integrating_Agents_with_FastAPI_Classwork.py         → http://127.0.0.1:8000/docs
   python 11.20_Integrating_Agents_with_FastAPI_Classwork.py test    → 10 built-in tests
   Agent mode when Ollama is running; otherwise a deterministic workflow with the same tools.
