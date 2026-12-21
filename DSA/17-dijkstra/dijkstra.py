import heapq
from math import inf


def shortest_distances(graph, start):
    if any(weight < 0 for edges in graph.values() for _, weight in edges):
        raise ValueError("Dijkstra requires non-negative edge weights")

    distances = {node: inf for node in graph}
    distances[start] = 0
    frontier = [(0, start)]

    while frontier:
        distance, node = heapq.heappop(frontier)
        if distance != distances[node]:
            continue
        for neighbor, weight in graph[node]:
            candidate = distance + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                heapq.heappush(frontier, (candidate, neighbor))
    return distances


def main():
    graph = {
        "A": [("B", 2), ("C", 8)],
        "B": [("C", 3)],
        "C": [],
        "island": [],
    }
    distances = shortest_distances(graph, "A")
    destination = "C"
    unreachable = "unreachable" if distances["island"] == inf else distances["island"]
    print(f"Shortest distance from A to C: {distances[destination]}")
    print(f"Distance to island: {unreachable}")


if __name__ == "__main__":
    main()
