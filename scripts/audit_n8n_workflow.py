import glob
import json

def audit():
    files = sorted(glob.glob("workflows/*.json"))
    print(f"Auditing {len(files)} workflow files...")
    for f in files:
        with open(f, "r", encoding="utf-8") as fp:
            data = json.load(fp)
        assert "nodes" in data and "connections" in data, f"Invalid n8n workflow structure in {f}"
    print("All workflow JSON files passed structural audit.")

if __name__ == "__main__":
    audit()
