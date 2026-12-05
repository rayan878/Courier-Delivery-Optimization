# Courier Delivery Optimization System

A Python command-line project integrating sorting, 0/1 knapsack dynamic programming, Dijkstra shortest paths, nearest-neighbor TSP approximation, and runtime benchmarking.

## Features
- Prioritizes parcels by earliest deadline, then highest priority.
- Uses 0/1 knapsack DP to maximize combined parcel value under a vehicle weight limit.
- Represents delivery locations as a weighted, undirected adjacency-list graph.
- Uses Dijkstra to calculate shortest paths and nearest-neighbor to build a delivery tour.
- Benchmarks the algorithm components and generates a runtime chart.

## Requirements
- Python 3.9+
- matplotlib (optional, required only for the chart)

## Run
Open a terminal in this project folder:

```bash
python main.py
```

Change vehicle capacity and display the DP table:

```bash
python main.py --capacity 18 --show-dp
```

Run performance tests and generate chart:

```bash
pip install -r requirements.txt
python benchmark.py
```

Run unit tests:

```bash
python -m unittest discover -s tests -v
```

## Dataset format
`data/parcels.csv` contains parcel ID, customer, deadline (24-hour HH:MM), priority (1-5), weight (kg), value (optimization score), and destination node.

`data/locations.csv` contains undirected edges with non-negative distance weights. The depot is named `DEPOT`.

## Algorithms and complexity
| Component | Technique | Typical complexity |
|---|---|---|
| Parcel ordering | Merge sort | O(n log n) |
| Package selection | 0/1 knapsack DP | O(nW) time and O(nW) space |
| Single-source shortest paths | Dijkstra + binary heap | O((V+E) log V) |
| Multi-stop route | Nearest neighbor with shortest-path legs | O(k * (V+E) log V) |

W is integer vehicle capacity, V/E are graph vertices/edges, and k is the number of selected delivery destinations. Nearest-neighbor is a heuristic; it does not guarantee the globally optimal TSP tour.

## Design assumptions
- All parcels are considered available for the same trip.
- Parcel value is a simplified business score used by knapsack; deadline and priority are used for the displayed sorting order, not as hard constraints in the knapsack objective.
- The graph is undirected and all distances are non-negative.
- The route returns to DEPOT when a return path exists.
- Distances are illustrative units, not real-world GPS distances.

## Suggested future improvements
- Add time-window feasibility and parcel expiry constraints.
- Use a multi-objective knapsack score combining value, urgency, and priority.
- Compare nearest-neighbor with 2-opt or Christofides for route quality.
- Use GPS road-network data and traffic-aware edge weights.
- Add a GUI/web dashboard, database persistence, and CSV export of trip manifests.

## Project evidence
- `results/sample_run.txt`: sample program output.
- `results/runtime_results.csv`: generated benchmark data.
- `charts/runtime_comparison.png`: generated benchmark chart.
- `project_report.docx`: phase-wise report and viva-ready algorithm explanation.
