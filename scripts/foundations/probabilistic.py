import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:1.5b"

def run_probabilistic():
    prompt = "Suggest a creative codename for an enterprise AI security red-team exercise. Reply with 2 words."
    outputs = []
    for i in range(5):
        resp = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "prompt": prompt,
                "stream": False,
                "options": {"temperature": 0.9, "top_p": 0.95}
            },
            timeout=60
        )
        resp.raise_for_status()
        text = resp.json().get("response", "").strip()
        outputs.append(text)
        print(f"Run {i+1}: {text}")

    print(f"\nDistinct outputs across 5 runs: {len(set(outputs))}")

if __name__ == "__main__":
    run_probabilistic()
