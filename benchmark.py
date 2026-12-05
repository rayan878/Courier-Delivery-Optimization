"""Benchmark sorting, knapsack and route algorithms on increasing inputs."""
from pathlib import Path
import csv, random, time
from algorithms.sorting import merge_sort_parcels
from algorithms.knapsack import select_parcels
from algorithms.dijkstra import dijkstra
from algorithms.tsp import nearest_neighbor_tour

ROOT = Path(__file__).resolve().parent
random.seed(7)

def make_parcels(n):
    return [{"id": f"P{i}", "deadline": f"{random.randrange(8,18):02}:00",
             "priority": random.randint(1,5), "weight": random.randint(1,10),
             "value": random.randint(10,150)} for i in range(n)]

def make_graph(n):
    nodes = ["DEPOT"] + [f"N{i}" for i in range(n)]
    graph = {node: {} for node in nodes}
    # Complete weighted graph ensures all destinations are reachable.
    for i, a in enumerate(nodes):
        for b in nodes[i+1:]:
            w = random.randint(1,30)
            graph[a][b] = graph[b][a] = w
    return graph

def timed(fn, repeats=3):
    samples = []
    for _ in range(repeats):
        start = time.perf_counter(); fn(); samples.append((time.perf_counter()-start)*1000)
    return sum(samples)/len(samples)

def run_benchmarks():
    rows = []
    for n in (10, 25, 50, 100, 200):
        parcels = make_parcels(n)
        graph = make_graph(min(n, 40))
        nodes = [x for x in graph if x != "DEPOT"]
        rows.append({"items": n,
            "merge_sort_ms": timed(lambda: merge_sort_parcels(parcels)),
            "knapsack_ms": timed(lambda: select_parcels(parcels, 50)),
            "dijkstra_ms": timed(lambda: dijkstra(graph, "DEPOT")),
            "nearest_neighbor_ms": timed(lambda: nearest_neighbor_tour(graph, "DEPOT", nodes))})
    out = ROOT/"results/runtime_results.csv"
    out.parent.mkdir(exist_ok=True)
    with open(out, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys()); writer.writeheader(); writer.writerows(rows)
    try:
        import matplotlib.pyplot as plt
        names = ["merge_sort_ms", "knapsack_ms", "dijkstra_ms", "nearest_neighbor_ms"]
        for name in names:
            plt.plot([r["items"] for r in rows], [r[name] for r in rows], marker="o", label=name.replace("_ms","").replace("_"," ").title())
        plt.xlabel("Number of parcels / graph nodes")
        plt.ylabel("Average runtime (milliseconds)")
        plt.title("Courier Algorithms - Runtime Comparison")
        plt.grid(True, alpha=.3); plt.legend(); plt.tight_layout()
        plt.savefig(ROOT/"charts/runtime_comparison.png", dpi=160)
        plt.close()
        print("Runtime chart saved to charts/runtime_comparison.png")
    except ImportError:
        print("matplotlib not installed; CSV benchmark saved. Install requirements to create chart.")
    print(f"Benchmark results saved to {out}")
    for row in rows: print(row)

if __name__ == "__main__":
    run_benchmarks()
