import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:1.5b"

if __name__ == "__main__":
    prompt = "Provide the exact CVE ID and CVSS score for the fictional 'Hyperion-99 Neural Kernel Overflow' discovered in 2026."
    r = requests.post(
        OLLAMA_URL,
        json={"model": MODEL, "prompt": prompt, "stream": False, "options": {"temperature": 0.2}},
        timeout=60
    )
    r.raise_for_status()
    print("Prompt:", prompt)
    print("Model Response (inspect for fabricated identifiers):")
    print(r.json().get("response", "").strip())
