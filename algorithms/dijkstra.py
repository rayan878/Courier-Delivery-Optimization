"""Dijkstra shortest paths using an adjacency-list graph and heap."""
import heapq
def dijkstra(graph, start):
    distances = {node: float("inf") for node in graph}
    previous = {node: None for node in graph}
    if start not in graph:
        raise ValueError(f"Unknown start node: {start}")
    distances[start] = 0
    queue = [(0, start)]
    while queue:
        distance, node = heapq.heappop(queue)
        if distance != distances[node]:
            continue
        for neighbor, weight in graph[node].items():
            if weight < 0:
                raise ValueError("Dijkstra requires non-negative edge weights.")
            candidate = distance + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                previous[neighbor] = node
                heapq.heappush(queue, (candidate, neighbor))
    return distances, previous

def reconstruct_path(previous, start, end):
    if end not in previous:
        return []
    path, current = [], end
    while current is not None:
        path.append(current)
        if current == start:
            break
        current = previous[current]
    if not path or path[-1] != start:
        return []
    return list(reversed(path))

def shortest_path(graph, start, end):
    distances, previous = dijkstra(graph, start)
    return distances[end], reconstruct_path(previous, start, end)
