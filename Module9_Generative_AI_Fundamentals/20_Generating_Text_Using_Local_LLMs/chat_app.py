"""A tiny local chatbot with memory and streaming. Run:  python chat_app.py"""
import ollama

MODEL = "llama3.2"
history = [{"role": "system", "content": "You are a helpful, friendly study buddy. Keep answers short."}]

print(f"Chatting with {MODEL}. Type quit to exit.")
while True:
    user = input("You: ").strip()
    if user.lower() in {"quit", "exit"}:
        break
    if not user:
        continue
    history.append({"role": "user", "content": user})
    history = history[:1] + history[1:][-10:]          # keep the last 10 messages
    print("AI : ", end="", flush=True)
    answer = ""
    for chunk in ollama.chat(model=MODEL, messages=history, stream=True):
        answer += chunk.message.content
        print(chunk.message.content, end="", flush=True)
    print()
    history.append({"role": "assistant", "content": answer})
