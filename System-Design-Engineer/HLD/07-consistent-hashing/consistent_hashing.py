"""Show key movement on a small consistent-hash ring."""

import hashlib


def point(value):
    digest = hashlib.sha256(value.encode("utf-8")).hexdigest()
    return int(digest[:8], 16)


def build_ring(nodes, virtual_nodes=20):
    ring = sorted(
        (point(f"{node}:{replica}"), node)
        for node in nodes
        for replica in range(virtual_nodes)
    )
    return ring


def owner(ring, key):
    key_point = point(key)
    for node_point, node in ring:
        if node_point >= key_point:
            return node
    return ring[0][1]


def main():
    keys = [f"learner-{number}" for number in range(8)]
    before = build_ring(["cache-a", "cache-b", "cache-c"])
    after = build_ring(["cache-a", "cache-b", "cache-c", "cache-d"])
    moved = [key for key in keys if owner(before, key) != owner(after, key)]
    print(f"Keys moved after adding cache-d: {moved}")


if __name__ == "__main__":
    main()
