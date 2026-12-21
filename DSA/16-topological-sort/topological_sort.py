from collections import deque


def topological_order(nodes, edges):
    adjacency = {node: [] for node in nodes}
    indegree = {node: 0 for node in nodes}
    for prerequisite, dependent in edges:
        adjacency[prerequisite].append(dependent)
        indegree[dependent] += 1

    ready = deque(node for node in nodes if indegree[node] == 0)
    order = []
    while ready:
        node = ready.popleft()
        order.append(node)
        for dependent in adjacency[node]:
            indegree[dependent] -= 1
            if indegree[dependent] == 0:
                ready.append(dependent)
    return order if len(order) == len(nodes) else None


def main():
    nodes = ["plan", "build", "test", "release", "review"]
    dependencies = [("plan", "build"), ("build", "test"), ("test", "release")]
    print(f"Valid task order: {topological_order(nodes, dependencies)}")


if __name__ == "__main__":
    main()
