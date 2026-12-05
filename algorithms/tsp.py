"""Nearest-neighbor approximation for a delivery tour."""
from .dijkstra import dijkstra, reconstruct_path

def nearest_neighbor_tour(graph, start, destinations):
    """
    Visit each destination once, repeatedly choosing the closest unvisited
    destination by shortest-path distance. Return expanded node route and cost.
    """
    unvisited = set(destinations)
    unvisited.discard(start)
    current, route, total = start, [start], 0
    while unvisited:
        distances, previous = dijkstra(graph, current)
        reachable = [(distances[node], node) for node in unvisited if distances[node] < float("inf")]
        if not reachable:
            raise ValueError(f"Some destinations are unreachable: {sorted(unvisited)}")
        distance, next_node = min(reachable)
        segment = reconstruct_path(previous, current, next_node)
        route.extend(segment[1:])
        total += distance
        current = next_node
        unvisited.remove(next_node)
    distances, previous = dijkstra(graph, current)
    if distances.get(start, float("inf")) < float("inf"):
        segment = reconstruct_path(previous, current, start)
        route.extend(segment[1:])
        total += distances[start]
    return route, total
