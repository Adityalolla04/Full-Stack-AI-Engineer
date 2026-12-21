# PACELC

[Back to HLD](../README.md) · [Runnable example](pacelc.py)

## Concept

PACELC extends CAP by asking about normal operation as well as partitions: if there is a partition, a system trades availability against consistency; else, it trades latency against consistency. The normal-operation side matters because coordination across replicas may add delay even when every network link is healthy.

## When it helps

Use PACELC when comparing replication and read/write policies for a workload that cares about both response time and freshness. A remote quorum can strengthen ordering but place an extra network round trip on the critical path. Local reads can be faster while returning a value that has not yet incorporated another region's writes.

## Design decisions and trade-offs

Analyze the actual configuration and operation rather than assigning a permanent product label. Record where replicas live, which nodes acknowledge writes, which replicas answer reads, and what coordination is required. Different endpoints can make different choices: a profile update may require read-your-writes, whereas a usage dashboard may prefer lower latency and eventual consistency.

## Failure modes

Ignoring the “else” case misses the latency cost paid during healthy operation. Assuming all reads or writes follow one policy hides meaningful differences between endpoints. A faster local acknowledgment may also increase the risk of losing data during failover, so latency should be considered alongside durability and recovery behavior.

## Example: cross-region notes

An application stores notes in two regions. Waiting for the remote region before acknowledging every edit improves the agreed durability and ordering story, but adds inter-region latency to writes. A local-first mode acknowledges quickly and synchronizes later; after a partition it can accept divergent edits only if the product defines conflict resolution or limits each note to one writer.

## Practice prompts

Compare local and cross-region acknowledgments for note edits during healthy operation and during a partition. Which operations need read-your-writes, what latency is added by coordination, and how would concurrent edits be resolved?

## Reference

[Daniel Abadi on PACELC; supplementary original notes](https://dbmsmusings.blogspot.com/2010/04/problems-with-cap-and-yahoos-little.html). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
