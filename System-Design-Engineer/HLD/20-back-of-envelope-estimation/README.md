# Back of Envelope Estimation

[Back to HLD](../README.md) · [Runnable example](back_of_envelope_estimation.py)

## Concept

Back-of-the-envelope estimation turns product assumptions into approximate traffic, capacity, storage, and bandwidth requirements. The goal is not exact prediction; it is to identify dominant costs, expose uncertain assumptions, and check whether an architectural idea is plausible. Keep units consistent and show the arithmetic so another designer can challenge the inputs.

## When it helps

Estimate early in a design exercise, before choosing databases, shard counts, or service sizes. Useful quantities include active users, actions per user, average and peak requests per second, payload size, retention, replication factor, and growth. A rough estimate also helps decide whether a system needs a cache, queue, partitioning, or a more modest first version.

## Design decisions and trade-offs

Start from an explicit workload and convert time units carefully: daily requests divided by 86,400 gives average requests per second; a peak multiplier estimates burst capacity. Storage is item count times average serialized size, adjusted for indexes, metadata, replication, and retention. Use ranges where behavior varies and identify which unknown measurement would most change the result. Avoid false precision and do not size solely for the average.

## Failure modes

Incorrect units can change capacity estimates by orders of magnitude. Ignoring skew, retries, peak multipliers, indexes, backups, or replication understates requirements. On the other hand, treating every theoretical maximum as simultaneous peak can lead to unnecessary expense. Assumptions presented as facts discourage validation against real telemetry.

## Example: document ingestion

Suppose 10,000 learners each upload two 5 MB documents per month. Raw monthly object growth is about 100 GB; a year retained without deletion is about 1.2 TB before metadata, versions, and replication. If 1,000 uploads arrive in a ten-minute class-start burst, ingestion averages roughly 1.7 uploads per second during that window, so queue depth and processing time matter more than the daily average.

## Practice prompts

Estimate monthly storage, peak upload bandwidth, and worker throughput for a document assistant. Show units, retention and replication assumptions, then identify the one workload measurement that would most change your architecture choice.

## Reference

[Reading reference; supplementary original study notes](https://algomaster.io/learn/system-design-interviews/course-roadmap). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
