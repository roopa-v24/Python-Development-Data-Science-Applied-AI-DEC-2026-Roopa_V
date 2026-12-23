UPSYNZ · MODULE 9 · GENERATIVE AI FUNDAMENTALS — HOW TO USE THE FILES
=====================================================================

1. PYTHON SETUP
   python -m venv .venv
   .venv\Scripts\activate              (macOS/Linux: source .venv/bin/activate)
   pip install -r 00_Setup/requirements.txt     (the optional block needs ~2 GB for PyTorch)

2. OLLAMA SETUP (needed for Units 9.14–9.20 and all cells marked "LOCAL-OLLAMA")
   • Windows / macOS: download the installer from https://ollama.com/download
   • Linux:           curl -fsSL https://ollama.com/install.sh | sh
   • Check:           ollama --version   and open http://localhost:11434 ("Ollama is running")
   • Models:          ollama pull llama3.2          (3B, ~2 GB — course default, 16 GB RAM laptops)
                      ollama pull llama3.2:1b       (~1.3 GB — for 8 GB RAM laptops)
                      ollama pull nomic-embed-text  (embeddings, Unit 9.8)
   Model names and sizes change over time — check https://ollama.com/library.

3. DATA — 00_Data (written for this course)
   corpus.txt / corpus.csv   100 sentences in 4 topics (food, cricket, technology, animals)
   reviews.csv               30 product reviews labelled positive / negative / neutral
   upsynz_faq.txt            a short course FAQ for system-prompt and search exercises

4. CLASSWORK NOTEBOOKS — what was executed and what you run yourself
   • Every concept cell (neural networks, tokenization, embeddings, attention, Transformer
     blocks, sampling, prompt templates, evaluation code) was executed: outputs are visible.
   • Cells headed "▶ RUN ON YOUR MACHINE" were NOT executed (no outputs). They need:
       – Ollama running with a model pulled            (LOCAL-OLLAMA)
       – the ollama command installed                   (LOCAL-CLI)
       – internet + transformers/torch for downloads    (LOCAL-HF)
     The Ollama code in these cells was tested against a simulated Ollama server that follows
     the official API, so the code works — but the actual model answers depend on your model.
   • Answers from LLMs vary between runs and models; that is expected.

5. EXTRA FILES
   16_…/Modelfile      example custom model:   ollama create upsynz-tutor -f Modelfile
   20_…/chat_app.py    terminal chatbot:       python chat_app.py
