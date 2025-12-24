import json

def parse_graph(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)
