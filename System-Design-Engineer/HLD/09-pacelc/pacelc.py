"""Compare synthetic latency and partition behavior for two write policies."""


def write_result(policy, remote_replica_available):
    if policy == "local":
        return {"ack_ms": 8, "accepted": True, "replica_wait": False}
    if remote_replica_available:
        return {"ack_ms": 72, "accepted": True, "replica_wait": True}
    return {"ack_ms": None, "accepted": False, "replica_wait": True}


def main():
    for policy in ("local", "quorum"):
        print(
            policy,
            "healthy:",
            write_result(policy, remote_replica_available=True),
        )
        print(
            policy,
            "partitioned:",
            write_result(policy, remote_replica_available=False),
        )


if __name__ == "__main__":
    main()
