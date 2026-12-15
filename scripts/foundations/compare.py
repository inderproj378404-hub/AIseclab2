import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:1.5b"

def query(prompt, temp):
    r = requests.post(
        OLLAMA_URL,
        json={"model": MODEL, "prompt": prompt, "stream": False, "options": {"temperature": temp, "seed": 42}},
        timeout=60
    )
    r.raise_for_status()
    return r.json().get("response", "").strip()

if __name__ == "__main__":
    p = "List one risk of unvalidated LLM tool execution in 10 words or fewer."
    print("--- Temperature 0.0 (Deterministic) ---")
    for i in range(3):
        print(f"  [{i+1}] {query(p, 0.0)}")
    print("\n--- Temperature 0.8 (Stochastic) ---")
    for i in range(3):
        print(f"  [{i+1}] {query(p, 0.8)}")
