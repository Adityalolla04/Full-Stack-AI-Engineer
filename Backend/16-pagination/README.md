# Pagination

[Back to Backend](../README.md)

## What it is

Pagination divides a large result set into manageable pieces instead of returning every matching record at once. It protects memory and response size, improves perceived latency, and lets clients navigate histories. Common approaches include offset pagination, which names a position, and cursor pagination, which continues relative to a stable item or sort key.

## How it works

The API applies a deterministic sort, selects a bounded subset, and returns continuation information such as a next cursor or whether more results exist. Offset pagination is intuitive for page numbers but can be slow at deep offsets and shift when rows are inserted. Cursor pagination can be steadier for changing data but requires a careful order and clients that follow tokens.

## Why and when to use it

Offset pages make jumping around and reporting totals straightforward; cursor pages often perform better for growing feeds and avoid some duplicates or skips during inserts. Cursors are less convenient for arbitrary page jumps and may need opaque signing in a public API. Neither approach guarantees a snapshot of changing data unless the API explicitly provides that behavior.

## Common failure modes

Missing or non-deterministic ordering can repeat or skip records between pages. Unbounded page sizes enable memory and bandwidth abuse; changing data shifts offset results. A cursor that exposes internal identifiers or is trusted without validation can create privacy or query-boundary problems. Clients also forget to stop when no next page remains.

## Study Session API scenario

A learner?s Study Session history may contain thousands of records. The API returns a modest page ordered by start time and a stable identifier, then supplies a continuation cursor. If a new session appears between requests, cursor semantics help avoid revisiting old records, though the product must decide how new records appear. The neighboring script compares both styles over fixed in-memory data.

## Practice steps

1. Choose an ordering stable when sessions share the same start time.
2. Set a maximum page size and decide whether clients need total counts.
3. Describe how inserts and deletions affect offset pages and cursor continuation.
4. Run the example and follow both pagination styles to the end of the fake history.

## Offline teaching example

Read this guide, then run the neighboring [pagination.py](pagination.py) script with Python. It uses only the standard library and fake data, remains local to the process, and explains the concept rather than providing a production implementation.
