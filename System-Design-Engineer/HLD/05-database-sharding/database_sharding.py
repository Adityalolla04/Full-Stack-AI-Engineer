"""Place synthetic tenant records on hash-partitioned database shards."""

import hashlib


def shard_for(tenant_id, shard_count):
    digest = hashlib.sha256(tenant_id.encode("utf-8")).digest()
    return int.from_bytes(digest[:4], "big") % shard_count


def main():
    documents = [
        ("tenant-a", "doc-1"),
        ("tenant-a", "doc-2"),
        ("tenant-b", "doc-3"),
        ("tenant-c", "doc-4"),
        ("tenant-d", "doc-5"),
    ]
    shard_count = 3
    shards = {number: [] for number in range(shard_count)}
    for tenant_id, document_id in documents:
        shards[shard_for(tenant_id, shard_count)].append((tenant_id, document_id))
    for shard, records in shards.items():
        print(f"shard-{shard}: {records}")


if __name__ == "__main__":
    main()
