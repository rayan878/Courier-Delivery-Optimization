"""CSV loading helpers."""
import csv
from pathlib import Path

def load_parcels(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        for key in ("priority", "weight", "value"):
            row[key] = int(row[key])
    return rows

def load_graph(path):
    graph = {}
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            a, b, w = row["from"], row["to"], float(row["distance"])
            graph.setdefault(a, {})[b] = w
            graph.setdefault(b, {})[a] = w
    return graph
