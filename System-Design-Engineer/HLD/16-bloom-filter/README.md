# Bloom Filter

[Back to HLD](../README.md) · [Runnable example](bloom_filter.py)

## Concept

A Bloom filter is a compact probabilistic structure for set membership. Several hash functions map each inserted item to bit positions in a bit array. A query that finds any required bit unset proves the item was never inserted; if all are set, the item may be present. Standard insert-only filters have false positives but no false negatives when implemented correctly.

## When it helps

Use a Bloom filter to avoid an expensive exact lookup when most queried values are absent and a small false-positive rate is acceptable. It is commonly placed in front of a database, cache, or remote service. A positive result must still be confirmed against the authoritative store; the filter should not decide authorization or prove that a record exists.

## Design decisions and trade-offs

Choose expected item count, bit-array size, number of hash functions, and acceptable false-positive probability. Larger filters reduce false positives but consume more memory. Standard Bloom filters do not support safe deletion because clearing a shared bit can create false negatives; counting Bloom filters support removal at greater space and complexity. Filters can be rebuilt or updated from a durable source of truth.

## Failure modes

As more items are inserted than planned, false-positive rates rise and the filter stops saving lookups. A positive treated as exact membership can hide missing data; stale or mismatched filters can cause needless misses or incorrect assumptions. Clearing bits to delete one item corrupts membership for other items that share those positions.

## Example: duplicate-upload checks

A document-ingestion service keeps a Bloom filter of known content hashes in front of a metadata database. A negative result skips a database lookup; a positive result triggers an exact query before rejecting a duplicate. The filter is rebuilt from committed records after a deployment, and database uniqueness remains the final correctness check.

## Practice prompts

Estimate how memory and false-positive probability change as the filter receives ten times its planned number of hashes. Which path performs the exact check, and how would you handle deletion or rebuilding without treating the filter as authoritative?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/system-design/bloom-filters). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
