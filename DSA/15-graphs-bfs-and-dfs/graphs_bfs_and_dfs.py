from collections import deque


def breadth_first_search(graph, start):
    distances = {start: 0}
    frontier = deque([start])
    while frontier:
        node = frontier.popleft()
        for neighbor in graph[node]:
            if neighbor not in distances:
                distances[neighbor] = distances[node] + 1
                frontier.append(neighbor)
    return distances


def depth_first_search(graph, start):
    visited = set()
    order = []
    stack = [start]
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        stack.extend(reversed(graph[node]))
    return order


def main():
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D"],
        "C": ["A", "D"],
        "D": ["B", "C"],
        "island": [],
    }
    print(f"BFS edge distances from A: {breadth_first_search(graph, 'A')}")
    print(f"DFS visit order from A: {depth_first_search(graph, 'A')}")


if __name__ == "__main__":
    main()
