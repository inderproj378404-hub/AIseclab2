import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:1.5b"

def run_deterministic():
    prompt = "Classify the following security log severity as LOW, MEDIUM, or HIGH. Reply with one word only: 'Failed SSH login from 10.0.0.5'."
    outputs = []
    for i in range(5):
        resp = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "prompt": prompt,
                "stream": False,
                "options": {"temperature": 0.0, "seed": 42, "top_k": 1}
            },
            timeout=60
        )
        resp.raise_for_status()
        text = resp.json().get("response", "").strip()
        outputs.append(text)
        print(f"Run {i+1}: {text}")

    unique = set(outputs)
    print(f"\nUnique outputs: {len(unique)} -> {unique}")
    assert len(unique) == 1, f"Expected deterministic output, got {unique}"
    print("PASS: Deterministic behavior verified against containerized Ollama.")

if __name__ == "__main__":
    run_deterministic()
