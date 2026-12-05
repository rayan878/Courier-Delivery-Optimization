"""Courier Delivery Optimization System - command-line application."""
from pathlib import Path
import argparse, time, csv
from algorithms.sorting import merge_sort_parcels
from algorithms.knapsack import select_parcels
from algorithms.dijkstra import shortest_path
from algorithms.tsp import nearest_neighbor_tour
from algorithms.io_utils import load_parcels, load_graph

ROOT = Path(__file__).resolve().parent

def run_pipeline(capacity=15, parcel_file=None, graph_file=None, show_dp=False):
    parcels = load_parcels(parcel_file or ROOT/"data/parcels.csv")
    graph = load_graph(graph_file or ROOT/"data/locations.csv")
    timings = {}

    t = time.perf_counter()
    prioritized = merge_sort_parcels(parcels)
    timings["Merge sort"] = time.perf_counter() - t

    t = time.perf_counter()
    selected, weight, value, dp = select_parcels(prioritized, capacity)
    timings["0/1 Knapsack DP"] = time.perf_counter() - t

    destinations = [p["destination"] for p in selected]
    t = time.perf_counter()
    tour, route_distance = nearest_neighbor_tour(graph, "DEPOT", destinations)
    timings["Nearest-neighbor + Dijkstra"] = time.perf_counter() - t

    print("\n" + "="*64)
    print("             COURIER DELIVERY OPTIMIZATION")
    print("="*64)
    print(f"Vehicle capacity: {capacity} kg")
    print("\n1) PARCEL PRIORITY (earliest deadline, highest priority)")
    for p in prioritized:
        print(f"  {p['id']} | {p['customer']:<8} | deadline {p['deadline']} | priority {p['priority']} | {p['weight']} kg")
    print("\n2) OPTIMAL PARCEL SELECTION (0/1 Knapsack)")
    for p in selected:
        print(f"  {p['id']} -> {p['customer']} ({p['destination']}) | {p['weight']} kg | value {p['value']}")
    print(f"  Total: {weight}/{capacity} kg | combined value: {value}")
    if show_dp:
        print("\nDP TABLE (rows=parcels, columns=capacity 0..W)")
        for row in dp:
            print(" ".join(f"{x:3}" for x in row))
    print("\n3) SHORTEST PATH EXAMPLE")
    if destinations:
        distance, path = shortest_path(graph, "DEPOT", destinations[0])
        print(f"  DEPOT -> {destinations[0]}: {' -> '.join(path)} ({distance:g} distance units)")
    print("\n4) DELIVERY TOUR (nearest-neighbor, shortest-path legs)")
    print("  " + " -> ".join(tour))
    print(f"  Total route distance: {route_distance:g} distance units")
    print("\n5) COMPONENT RUNTIME")
    for name, seconds in timings.items():
        print(f"  {name:<32} {seconds*1000:.4f} ms")
    print("="*64)
    return {"prioritized": prioritized, "selected": selected, "weight": weight,
            "value": value, "tour": tour, "distance": route_distance, "timings": timings}

def main():
    parser = argparse.ArgumentParser(description="Courier Delivery Optimization System")
    parser.add_argument("--capacity", type=int, default=15, help="vehicle capacity in kg")
    parser.add_argument("--show-dp", action="store_true", help="print the knapsack DP table")
    args = parser.parse_args()
    if args.capacity < 0:
        parser.error("capacity must be non-negative")
    run_pipeline(args.capacity, show_dp=args.show_dp)

if __name__ == "__main__":
    main()
