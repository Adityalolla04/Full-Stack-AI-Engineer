# 25. Observability and Tracing

Observability helps answer **what happened during a request and why** using the data an application emits. For an LLM agent, this usually means recording model calls, tool calls, errors, timing, and how each operation relates to the others under a shared **trace ID**.

- **Logs** – discrete events ("tool failed").
- **Metrics** – aggregates over time (p95 latency, tokens per day, error rate).
- **Traces** – the tree of timed **spans** for one request.

## Example: tracing a failed tool call

Users say the support bot sometimes answers *"get_bill failed"*. Metrics show `tool.errors{tool=get_bill}` rising; a trace for one such request shows the `tool.get_bill` span in ERROR with *TimeoutError after 5s*, while the root `agent.turn` span is marked *answered with degraded data*. The JSON log lines carry the same `trace_id`, so support can jump from a complaint to the exact trace — with the customer's phone and email already redacted.

## Run the example

```bash
python LLM/25-observability-and-tracing/observability_and_tracing.py
```

Standard library for the from-scratch tracer; the last section uses the real `opentelemetry-sdk` if it is installed (`pip install opentelemetry-sdk`) and otherwise prints the reference code.

## What the example instruments

| Piece | Details |
|---|---|
| **Span** | `trace_id` (32 hex), `span_id` (16 hex), `parent_id`, `kind` (SERVER/CLIENT/INTERNAL), attributes, events, status (UNSET/OK/ERROR), duration |
| **Context propagation** | `contextvars.ContextVar` holds the current span; child spans pick up the parent automatically — including inside `asyncio.gather` tasks (each task copies the context) |
| **W3C traceparent** | `00-<trace_id>-<span_id>-01` header to continue the trace in another service |
| **TracedLLM** | wraps any `.chat()`; records OpenTelemetry **GenAI semantic conventions**: `gen_ai.operation.name`, `gen_ai.system`, `gen_ai.request.model`, `gen_ai.usage.input_tokens`, `gen_ai.usage.output_tokens`, `gen_ai.response.finish_reasons`, plus computed `llm.cost_usd` |
| **Traced tools** | one span per tool call (`gen_ai.tool.name`), exceptions recorded on the span, error counters |
| **Structured logs** | JSON lines with `trace_id`/`span_id` → logs ↔ traces correlation |
| **Metrics** | counters (requests by status, tokens by direction, cost, tool calls/errors) and histograms with **p50/p95** |
| **PII redaction** | phones/emails masked **before** export — logs, span attributes, events |
| **Viewers/exporters** | ASCII trace tree with a timeline bar; JSONL exporter (one span per line, like an OTLP batch) |
| **Real OTel** | `TracerProvider` + `SimpleSpanProcessor` + `InMemorySpanExporter`, showing the same parent/child IDs |

## What to record in an LLM application

- **Per LLM call**: model, parameters, input/output tokens, cached tokens, cost, latency (and time-to-first-token for streaming), stop reason, prompt version, (opt-in, redacted) prompt/response content.
- **Per tool call**: name, arguments, result size, error, latency.
- **Per request/session**: user/tenant (pseudonymous), steps, tool count, total cost, outcome, guardrail decisions, user feedback.
- **Golden signals**: latency, traffic, errors, saturation — plus **cost** and **quality** (eval scores on sampled traces).

## Design trade-offs

- **Content capture vs privacy**: full prompts are gold for debugging but contain PII and are large. OTel GenAI makes content opt-in; redact, sample, and restrict access.
- **Sampling**: head sampling is cheap but may drop the interesting failures; tail sampling (keep errors/slow traces) needs a collector buffer.
- **Cardinality**: never put user IDs or free text in metric labels — use them in traces/logs instead.
- **SimpleSpanProcessor vs BatchSpanProcessor**: simple exports synchronously (good for tests); batch is for production.
- **Vendor SDK vs OpenTelemetry**: vendor SDKs are quick; OTel keeps you portable across backends.

## Failure modes

- No trace/correlation ID in logs → can't connect a complaint to what happened.
- Context lost across threads/async/queues → orphan spans (propagate context explicitly).
- Logging raw prompts with PII/secrets into a third-party tool.
- Metric label explosion (per-user labels) → expensive, slow dashboards.
- Only tracking latency, not **cost** — a looping agent quietly burns budget.
- Swallowing tool errors so dashboards look green while answers degrade (the demo marks the root span ERROR).

## Operating observability in production

Create one trace per request, with a root span that records non-sensitive user or session identifiers and the prompt version. Add GenAI semantic attributes, token counts, and cost to model spans; record tool errors and propagate request status. Correlate structured JSON logs through `trace_id`, and redact personal data before exporting telemetry.

Track request and error rates, latency percentiles, token usage, and cost. Alert on error, latency, cost, and guardrail-block spikes. Choose a sampling policy that retains useful failures, set retention limits and access controls, and use sampled traces to improve online evaluations and the golden dataset.

## Tools and frameworks

**OpenTelemetry** (SDK, Collector, GenAI semantic conventions), **OpenLLMetry / Traceloop**, **OpenInference + Arize Phoenix**, **LangSmith**, **Langfuse**, **Weights & Biases Weave**, **Helicone**, **Braintrust**, Datadog LLM Observability, Honeycomb, Grafana Tempo + Prometheus + Loki, Jaeger.

## Interview questions (with model answers)

**1. Logs, metrics and traces — what is each for?**
Logs record individual events with detail; metrics are cheap aggregates for dashboards and alerts (rates, percentiles); traces show the causal, timed tree of operations inside one request. You alert on metrics, investigate with traces, and read logs for detail — joined by trace IDs.

**2. What would you put on an LLM span?**
Model and parameters, input/output (and cached) tokens, cost, latency/time-to-first-token, finish reason, prompt template version, and — opt-in and redacted — the prompt and response. Follow the OTel GenAI conventions (`gen_ai.*`) so any backend understands it.

**3. How does trace context propagate across async code and services?**
In-process via context variables (Python `contextvars`): each asyncio task copies the current context, so child spans find their parent. Across services via headers (W3C `traceparent`), which the receiving service extracts to continue the same trace.

**4. Users report the agent is slow. How do you debug it?**
Check p95 latency metrics to confirm and scope (which route/model/tenant), then open slow traces and look at the span waterfall: is it the model (long outputs, many steps), a slow tool, sequential calls that could be parallel, or retries? Fix the biggest span, then verify on the metrics.

**5. How do you keep observability from becoming a privacy problem?**
Redact PII before export, make prompt/response capture opt-in and sampled, use pseudonymous user IDs, restrict access and retention, keep sensitive data out of metric labels, and prefer self-hosted or contractually covered backends.

## Key idea

Trace every important model and tool operation, connect logs with trace IDs, and measure latency, errors, and cost. Redact sensitive information before telemetry leaves the process so that investigations can explain failures without creating a new privacy risk.

## Captured output

Saved by `python LLM/run_agent_concepts.py` to [`../outputs/25-observability-and-tracing.txt`](../outputs/25-observability-and-tracing.txt). IDs and timings change on every run.

<!-- OUTPUT:25-observability-and-tracing -->
<details open>
<summary>outputs/25-observability-and-tracing.txt</summary>

```text
Command: python LLM/25-observability-and-tracing/observability_and_tracing.py


==============================================================================
1) One request = one trace (agent.turn -> llm.chat / tool.* spans)
==============================================================================
   answer: major outage in 75001 caused by fiber cut, estimated fix in 6 hours.
   trace_id=90e77af255c6d9412d0c1daa52d6fb06
   agent.turn                     156.2 ms  ###############             
     llm.chat                      60.0 ms  #####                        tokens=414/25 cost=$0.00269
     tool.check_outage             10.6 ms        #                     
     llm.chat                      85.1 ms         ########              tokens=516/24 cost=$0.00318

==============================================================================
2) A failing tool: the error is on the span, the request still answers
==============================================================================
   answer: get_bill failed (ERROR: TimeoutError: get_bill upstream timed out after 5s).
   trace_id=a522c522c7123db0ead4452c5a2f4270
   agent.turn                     170.5 ms  #################            [ERROR: a tool failed; answered with degraded data]
     llm.chat                      70.4 ms  #######                      tokens=406/24 cost=$0.00263
     tool.get_bill                 10.5 ms         #                     [ERROR: TimeoutError: get_bill upstream timed out after 5s]
     llm.chat                      89.2 ms          ########             tokens=484/26 cost=$0.00307

==============================================================================
3) Context propagation across asyncio.gather (children keep the parent)
==============================================================================
   W3C traceparent to forward downstream: 00-80dd1e734e2d6fedd051af5c93a92644-018e79bae0b416a5-01
   trace_id=80dd1e734e2d6fedd051af5c93a92644
   fanout.checks                   33.0 ms  ###                         
     async.outage                  32.7 ms  ###                         
     async.bill                    32.7 ms  ###                         
     async.sim                     32.7 ms  ###                         

==============================================================================
4) Traffic -> metrics (counters, p50/p95 latency, cost)
==============================================================================
   counter   agent.requests             {'status': 'ERROR'}                1
   counter   agent.requests             {'status': 'OK'}                   13
   counter   llm.cost_usd               {}                                 0.078665
   counter   llm.tokens                 {'direction': 'input'}             12598
   counter   llm.tokens                 {'direction': 'output'}            627
   counter   tool.calls                 {'tool': 'check_outage'}           7
   counter   tool.calls                 {'tool': 'check_sim_swap'}         2
   counter   tool.calls                 {'tool': 'get_bill'}               4
   counter   tool.errors                {'tool': 'get_bill'}               1
   histogram llm.latency_ms             {'model': 'claude-opus-5-5'}       n=28  p50=  83.88  p95= 110.38
   histogram span.duration_ms           {'span': 'agent.turn'}             n=14  p50= 165.76  p95= 211.16
   histogram span.duration_ms           {'span': 'llm.chat'}               n=28  p50=  83.94  p95= 110.46

==============================================================================
5) Structured JSON logs (PII redacted, joined to traces by trace_id)
==============================================================================
   {"ts": 1797708752.177, "level": "INFO", "msg": "request received", "trace_id": "90e77af255c6d9412d0c1daa52d6fb06", "span_id": "2a8420a881b62990", "user_id": "u-42", "text": "No signal in 75001, my phone is 555-****, email [EMAIL]"}
   {"ts": 1797708752.239, "level": "INFO", "msg": "llm call", "trace_id": "90e77af255c6d9412d0c1daa52d6fb06", "span_id": "1371841880356ca0", "model": "claude-opus-5-5", "input_tokens": 414, "output_tokens": 25, "stop_reason": "tool_use"}
   {"ts": 1797708752.333, "level": "INFO", "msg": "llm call", "trace_id": "90e77af255c6d9412d0c1daa52d6fb06", "span_id": "cb20371373d70524", "model": "claude-opus-5-5", "input_tokens": 516, "output_tokens": 24, "stop_reason": "end_turn"}
   {"ts": 1797708752.333, "level": "INFO", "msg": "response sent", "trace_id": "90e77af255c6d9412d0c1daa52d6fb06", "span_id": "2a8420a881b62990", "steps": 2}
   ... 57 log lines total

==============================================================================
6) Export spans as JSONL (what an OTLP exporter would ship)
==============================================================================
   wrote 60 spans to agent_traces.jsonl; first span (redacted):
   {"trace_id": "90e77af255c6d9412d0c1daa52d6fb06", "span_id": "1371841880356ca0", "parent_span_id": "2a8420a881b62990", "name": "llm.chat", "kind": "CLIENT", "duration_ms": 59.97, "status": "OK", "attributes": {"service.name": "telecom-support-agent", "gen_ai.operation.name": "chat", "gen_ai.system": "anthropic", "gen_ai.request.model": "claude-opus-5-5", "gen_ai.request.max_tokens": 1024, "gen_ai.u ...

==============================================================================
7) The same with the real opentelemetry-sdk
==============================================================================
   reference code:
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor, ConsoleSpanExporter
# production: BatchSpanProcessor(OTLPSpanExporter(endpoint="http://collector:4317"))

provider = TracerProvider()
provider.add_span_processor(SimpleSpanProcessor(ConsoleSpanExporter()))
trace.set_tracer_provider(provider)
tracer = trace.get_tracer("telecom-agent")

with tracer.start_as_current_span("agent.turn") as root:
    root.set_attribute("user.id", "u-42")
    with tracer.start_as_current_span("llm.chat") as span:
        span.set_attribute("gen_ai.request.model", "claude-opus-5-5")
        span.set_attribute("gen_ai.usage.input_tokens", 812)
        span.set_attribute("gen_ai.usage.output_tokens", 64)

   spans captured by the real SDK (InMemorySpanExporter):
     llm.chat    trace=705d27b858f3621ebcc577d6dc937328 span=3a821e32d33a4d2b parent=949944570c93cf6f attrs={'gen_ai.request.model': 'claude-opus-5-5', 'gen_ai.usage.input_tokens': 812, 'gen_ai.usage.output_tokens': 64}
     agent.turn  trace=705d27b858f3621ebcc577d6dc937328 span=949944570c93cf6f parent=None attrs={'user.id': 'u-42'}


[runner] Exit status: success
```

</details>
<!-- /OUTPUT:25-observability-and-tracing -->
