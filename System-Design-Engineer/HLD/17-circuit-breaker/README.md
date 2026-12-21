# Circuit Breaker

[Back to HLD](../README.md) · [Runnable example](circuit_breaker.py)

## Concept

A circuit breaker watches calls to a dependency and changes how new calls are handled after failures cross a threshold. In the closed state, calls flow normally while failures are counted. The open state fails quickly or uses a fallback instead of continuing to burden the dependency. After a delay, the half-open state allows a limited number of probes to test recovery.

## When it helps

Use a breaker around a remote dependency that can become slow or unavailable and where repeated calls would consume threads, connections, or queue capacity. It complements deadlines, bulkheads, and bounded retries; it does not make the dependency healthy or guarantee a successful fallback. A breaker is less useful for ordinary validation errors that do not indicate dependency health.

## Design decisions and trade-offs

Choose the failure types counted, sample window, trip threshold, open duration, probe count, and fallback. Keep breakers scoped to the dependency and meaningful traffic class so one failing operation does not block unrelated work. Thresholds that are too sensitive cause unnecessary rejection; slow thresholds allow resource exhaustion. Share state only when the operational benefits outweigh coordination and failure coupling.

## Failure modes

Retries at multiple layers can amplify an outage before the breaker trips. A half-open probe burst can overload a dependency that is only partly recovered. Treating every error as a dependency failure can open the breaker on client mistakes, while an overly broad fallback can return misleading or unsafe results. A process-local breaker also means each replica may transition at a different time.

## Example: model-service outage

An answer API calls a model service with a short deadline and a small retry budget. After repeated timeouts in a rolling window, its breaker opens briefly and returns a clear temporary-unavailable response rather than filling request queues. It then admits one half-open probe; a successful response closes the breaker, while failure restarts the cool-down.

## Practice prompts

Define counted failures, thresholds, open duration, and probe behavior for an answer endpoint. Which failures should not trip the breaker, and what response is safe while the model service is unavailable?

## Reference

[AlgoMaster reading reference; concise original study notes](https://algomaster.io/learn/system-design/circuit-breaker-pattern). Consult the linked material for the full lesson; these are concise original notes, not copied course content. References checked on 2026-11-07.
