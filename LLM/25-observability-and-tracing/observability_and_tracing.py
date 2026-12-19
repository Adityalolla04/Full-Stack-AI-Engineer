"""observability_and_tracing.py - seeing inside an agent in production.

Logs tell you THAT something happened, metrics tell you HOW OFTEN / HOW SLOW,
traces tell you WHERE time and money went inside one request. For agents you
need all three, plus the prompts, tool calls and token costs.

Built from scratch (same shape as OpenTelemetry, so the concepts transfer):
  * Tracer + Span: trace_id / span_id / parent_id, attributes, events, status
  * context propagation with contextvars - works across asyncio.gather too
  * TracedLLM: wraps any LLM, records gen_ai.* semantic-convention attributes
    (model, input/output tokens, finish reason) and computes cost
  * traced tools (one span per tool call, errors recorded)
  * structured JSON logs that carry the trace_id (logs <-> traces correlation)
  * metrics: counters and latency histograms with p50 / p95
  * PII redaction BEFORE export (phones, emails never leave the process)
  * a trace-tree printer and a JSONL exporter (one span per line)
  * at the end: the same idea with the real opentelemetry-sdk, if installed

Run:  python LLM/25-observability-and-tracing/observability_and_tracing.py
"""

from __future__ import annotations

import asyncio
import contextvars
import json
import random
import re
import secrets
import sys
import tempfile
import time
from collections import defaultdict
from contextlib import contextmanager
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import (TOOL_IMPLS, AgentHooks, banner, get_llm, keyword_policy,  # noqa: E402
                    run_agent, tool_list)

# ---------------------------------------------------------------------------
# 1. Tracer and spans
# ---------------------------------------------------------------------------

_current_span: contextvars.ContextVar["Span | None"] = contextvars.ContextVar("current_span", default=None)


@dataclass
class Span:
    name: str
    trace_id: str
    span_id: str
    parent_id: str | None
    kind: str = "INTERNAL"
    start: float = field(default_factory=time.perf_counter)
    end: float | None = None
    attributes: dict = field(default_factory=dict)
    events: list[dict] = field(default_factory=list)
    status: str = "UNSET"          # UNSET | OK | ERROR
    status_message: str = ""

    def set_attribute(self, key: str, value):
        self.attributes[key] = value

    def add_event(self, name: str, **attrs):
        self.events.append({"name": name, "t_ms": round((time.perf_counter() - self.start) * 1000, 2), **attrs})

    def record_exception(self, exc: BaseException):
        self.status, self.status_message = "ERROR", f"{type(exc).__name__}: {exc}"
        self.add_event("exception", type=type(exc).__name__, message=str(exc))

    @property
    def duration_ms(self) -> float:
        return round(((self.end or time.perf_counter()) - self.start) * 1000, 2)


class Tracer:
    def __init__(self, service: str):
        self.service = service
        self.finished: list[Span] = []

    @contextmanager
    def start_span(self, name: str, kind: str = "INTERNAL", **attributes):
        parent = _current_span.get()
        span = Span(name=name,
                    trace_id=parent.trace_id if parent else secrets.token_hex(16),   # 32 hex = W3C trace id
                    span_id=secrets.token_hex(8),                                    # 16 hex = span id
                    parent_id=parent.span_id if parent else None,
                    kind=kind, attributes={"service.name": self.service, **attributes})
        token = _current_span.set(span)          # child spans see this span as their parent
        try:
            yield span
            if span.status == "UNSET":
                span.status = "OK"
        except Exception as e:
            span.record_exception(e)
            raise
        finally:
            span.end = time.perf_counter()
            _current_span.reset(token)
            self.finished.append(span)
            METRICS.observe("span.duration_ms", span.duration_ms, span=name)

    def traceparent(self) -> str:
        """W3C header to propagate the trace to another service over HTTP."""
        s = _current_span.get()
        return f"00-{s.trace_id}-{s.span_id}-01" if s else ""


# ---------------------------------------------------------------------------
# 2. Metrics
# ---------------------------------------------------------------------------

class Metrics:
    def __init__(self):
        self.counters: dict[tuple, float] = defaultdict(float)
        self.histograms: dict[tuple, list[float]] = defaultdict(list)

    def inc(self, metric: str, value: float = 1, **labels):
        name = metric
        self.counters[(name, tuple(sorted(labels.items())))] += value

    def observe(self, metric: str, value: float, **labels):
        name = metric
        self.histograms[(name, tuple(sorted(labels.items())))].append(value)

    @staticmethod
    def percentile(values: list[float], p: float) -> float:
        s = sorted(values)
        k = (len(s) - 1) * p / 100
        lo, hi = int(k), min(int(k) + 1, len(s) - 1)
        return s[lo] + (s[hi] - s[lo]) * (k - lo)

    def report(self):
        for (name, labels), v in sorted(self.counters.items()):
            print(f"   counter   {name:<26} {dict(labels)!s:<34} {v:g}")
        for (name, labels), vals in sorted(self.histograms.items()):
            if name != "span.duration_ms" or dict(labels).get("span") in ("agent.turn", "llm.chat"):
                print(f"   histogram {name:<26} {dict(labels)!s:<34} n={len(vals):<3} "
                      f"p50={self.percentile(vals, 50):7.2f}  p95={self.percentile(vals, 95):7.2f}")


METRICS = Metrics()

# ---------------------------------------------------------------------------
# 3. Structured logs with trace correlation
# ---------------------------------------------------------------------------

LOG_LINES: list[str] = []


def log(level: str, msg: str, **fields):
    span = _current_span.get()
    record = {"ts": round(time.time(), 3), "level": level, "msg": msg,
              "trace_id": span.trace_id if span else None, "span_id": span.span_id if span else None,
              **fields}
    LOG_LINES.append(json.dumps(redact(record)))


# ---------------------------------------------------------------------------
# 4. PII redaction before export
# ---------------------------------------------------------------------------

def redact(obj):
    if isinstance(obj, str):
        obj = re.sub(r"\b555-\d{4}\b", "555-****", obj)
        return re.sub(r"\b[\w.+-]+@[\w-]+\.[\w.]+\b", "[EMAIL]", obj)
    if isinstance(obj, dict):
        return {k: redact(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [redact(v) for v in obj]
    return obj


# ---------------------------------------------------------------------------
# 5. Instrumentation: LLM wrapper and tools
# ---------------------------------------------------------------------------

PRICE_PER_MTOK = {"claude-opus-5-5": (5.00, 25.00), "mock": (5.00, 25.00)}   # illustrative USD per 1M tokens


class TracedLLM:
    """Decorator around any object with .chat(). Follows the OTel GenAI conventions."""

    def __init__(self, inner, tracer: Tracer, model: str = "claude-opus-5-5", latency_ms: tuple = (40, 120)):
        self.inner, self.tracer, self.model, self.latency = inner, tracer, model, latency_ms
        self.rng = random.Random(3)

    def chat(self, system, messages, tools=None, max_tokens=1024):
        with self.tracer.start_span("llm.chat", kind="CLIENT", **{
                "gen_ai.operation.name": "chat", "gen_ai.system": "anthropic",
                "gen_ai.request.model": self.model, "gen_ai.request.max_tokens": max_tokens}) as span:
            time.sleep(self.rng.uniform(*self.latency) / 1000)   # pretend network + generation time
            resp = self.inner.chat(system, messages, tools, max_tokens)
            inp, out = resp.usage["input_tokens"], resp.usage["output_tokens"]
            price_in, price_out = PRICE_PER_MTOK.get(self.model, (0, 0))
            cost = inp / 1e6 * price_in + out / 1e6 * price_out
            span.set_attribute("gen_ai.usage.input_tokens", inp)
            span.set_attribute("gen_ai.usage.output_tokens", out)
            span.set_attribute("gen_ai.response.finish_reasons", [resp.stop_reason])
            span.set_attribute("llm.cost_usd", round(cost, 6))
            # Prompt/response content is opt-in in OTel (privacy + size). We keep a redacted preview.
            span.add_event("gen_ai.content.prompt", preview=redact(json.dumps(messages[-1]["content"])[:120]))
            METRICS.inc("llm.tokens", inp, direction="input")
            METRICS.inc("llm.tokens", out, direction="output")
            METRICS.inc("llm.cost_usd", cost)
            METRICS.observe("llm.latency_ms", span.duration_ms, model=self.model)
            log("INFO", "llm call", model=self.model, input_tokens=inp, output_tokens=out,
                stop_reason=resp.stop_reason)
            return resp


def traced_tools(tracer: Tracer, impls: dict, fail_on: set[str] = frozenset()) -> dict:
    def wrap(name, fn):
        def run(**kwargs):
            with tracer.start_span(f"tool.{name}", **{"gen_ai.tool.name": name,
                                                      "tool.args": json.dumps(kwargs)}) as span:
                time.sleep(0.01)
                if name in fail_on:
                    METRICS.inc("tool.errors", tool=name)
                    log("ERROR", "tool failed", tool=name)
                    raise TimeoutError(f"{name} upstream timed out after 5s")
                result = fn(**kwargs)
                span.set_attribute("tool.result_size", len(json.dumps(result)))
                METRICS.inc("tool.calls", tool=name)
                return result
        return run
    return {n: wrap(n, f) for n, f in impls.items()}


def handle_request(tracer: Tracer, llm, user_id: str, text: str, fail_on: set[str] = frozenset()):
    """One user turn = one trace. The root span is the unit you search for in a UI."""
    with tracer.start_span("agent.turn", kind="SERVER", **{"user.id": user_id, "input.preview": text}) as root:
        log("INFO", "request received", user_id=user_id, text=text)
        impls = traced_tools(tracer, TOOL_IMPLS, fail_on)
        hooks = AgentHooks(after_tool=lambda n, a, c, err: root.add_event("tool_result", tool=n, error=err))
        res = run_agent(llm, "You are a telecom support agent.", [{"role": "user", "content": text}],
                        tool_list(*TOOL_IMPLS), impls, max_steps=4, hooks=hooks)
        root.set_attribute("agent.steps", res.steps)
        root.set_attribute("agent.tool_calls", len(res.tool_calls))
        root.set_attribute("output.preview", res.output[:80])
        if any(e["error"] for e in root.events if e["name"] == "tool_result"):
            root.status, root.status_message = "ERROR", "a tool failed; answered with degraded data"
        METRICS.inc("agent.requests", status=root.status if root.status != "UNSET" else "OK")
        log("INFO", "response sent", steps=res.steps)
        return res.output


# ---------------------------------------------------------------------------
# 6. Exporters / viewers
# ---------------------------------------------------------------------------

def print_tree(spans: list[Span], trace_id: str):
    spans = [s for s in spans if s.trace_id == trace_id]
    children = defaultdict(list)
    for s in spans:
        children[s.parent_id].append(s)
    root = next(s for s in spans if s.parent_id is None)
    t0 = root.start

    def walk(s: Span, depth: int):
        offset = (s.start - t0) * 1000
        bar = " " * int(offset / 10) + "#" * max(1, int(s.duration_ms / 10))
        extra = ""
        if "gen_ai.usage.input_tokens" in s.attributes:
            extra = (f" tokens={s.attributes['gen_ai.usage.input_tokens']}/"
                     f"{s.attributes['gen_ai.usage.output_tokens']} cost=${s.attributes['llm.cost_usd']:.5f}")
        status = "" if s.status == "OK" else f" [{s.status}: {s.status_message}]"
        print(f"   {'  ' * depth}{s.name:<{28 - 2 * depth}} {s.duration_ms:7.1f} ms  {bar:<28}{extra}{status}")
        for c in sorted(children[s.span_id], key=lambda c: c.start):
            walk(c, depth + 1)

    print(f"   trace_id={trace_id}")
    walk(root, 0)


def export_jsonl(spans: list[Span], path: Path):
    with path.open("w", encoding="utf-8") as f:
        for s in spans:
            f.write(json.dumps(redact({
                "trace_id": s.trace_id, "span_id": s.span_id, "parent_span_id": s.parent_id,
                "name": s.name, "kind": s.kind, "duration_ms": s.duration_ms, "status": s.status,
                "attributes": s.attributes, "events": s.events})) + "\n")


# ---------------------------------------------------------------------------
# 7. The real OpenTelemetry SDK (reference)
# ---------------------------------------------------------------------------

OTEL_SNIPPET = '''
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
'''


def demo_real_otel():
    try:
        from opentelemetry.sdk.trace import TracerProvider
        from opentelemetry.sdk.trace.export import SimpleSpanProcessor
        from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter
    except ImportError:
        print("   opentelemetry-sdk not installed (pip install opentelemetry-sdk). Reference code:")
        print(OTEL_SNIPPET)
        return
    print("   reference code:" + OTEL_SNIPPET)
    exporter = InMemorySpanExporter()
    provider = TracerProvider()
    provider.add_span_processor(SimpleSpanProcessor(exporter))
    tracer = provider.get_tracer("telecom-agent")
    with tracer.start_as_current_span("agent.turn") as root:
        root.set_attribute("user.id", "u-42")
        with tracer.start_as_current_span("llm.chat") as span:
            span.set_attribute("gen_ai.request.model", "claude-opus-5-5")
            span.set_attribute("gen_ai.usage.input_tokens", 812)
            span.set_attribute("gen_ai.usage.output_tokens", 64)
    print("   spans captured by the real SDK (InMemorySpanExporter):")
    for s in exporter.get_finished_spans():
        parent = f"{s.parent.span_id:016x}" if s.parent else None
        print(f"     {s.name:<11} trace={s.context.trace_id:032x} span={s.context.span_id:016x} "
              f"parent={parent} attrs={dict(s.attributes)}")


def main():
    tracer = Tracer("telecom-support-agent")
    llm = TracedLLM(get_llm(keyword_policy), tracer)

    banner("1) One request = one trace (agent.turn -> llm.chat / tool.* spans)")
    answer = handle_request(tracer, llm, "u-42", "No signal in 75001, my phone is 555-0142, email priya@example.com")
    print(f"   answer: {answer}")
    print_tree(tracer.finished, tracer.finished[-1].trace_id)

    banner("2) A failing tool: the error is on the span, the request still answers")
    answer = handle_request(tracer, llm, "u-77", "My bill for 555-0199 looks wrong", fail_on={"get_bill"})
    print(f"   answer: {answer}")
    print_tree(tracer.finished, tracer.finished[-1].trace_id)

    banner("3) Context propagation across asyncio.gather (children keep the parent)")

    async def parallel_checks():
        with tracer.start_span("fanout.checks") as parent:
            async def check(name, fn, arg):
                with tracer.start_span(f"async.{name}"):
                    await asyncio.sleep(0.03)
                    return fn(arg)
            await asyncio.gather(check("outage", TOOL_IMPLS["check_outage"], "75001"),
                                 check("bill", TOOL_IMPLS["get_bill"], "555-0142"),
                                 check("sim", TOOL_IMPLS["check_sim_swap"], "555-0142"))
            print(f"   W3C traceparent to forward downstream: {tracer.traceparent()}")
            return parent.trace_id

    tid = asyncio.run(parallel_checks())
    print_tree(tracer.finished, tid)

    banner("4) Traffic -> metrics (counters, p50/p95 latency, cost)")
    questions = ["Outage in 10001?", "bill please 555-0142", "SIM swapped? 555-0177", "Is 94105 down?",
                 "slow internet in 75001", "My bill 555-0199"]
    for i in range(12):
        handle_request(tracer, llm, f"u-{i}", questions[i % len(questions)])
    METRICS.report()

    banner("5) Structured JSON logs (PII redacted, joined to traces by trace_id)")
    for line in LOG_LINES[:4]:
        print("   " + line)
    print(f"   ... {len(LOG_LINES)} log lines total")

    banner("6) Export spans as JSONL (what an OTLP exporter would ship)")
    out = Path(tempfile.gettempdir()) / "agent_traces.jsonl"
    export_jsonl(tracer.finished, out)
    first = json.loads(out.read_text(encoding="utf-8").splitlines()[0])
    print(f"   wrote {len(tracer.finished)} spans to {out.name}; first span (redacted):")
    print("   " + json.dumps(first)[:400] + " ...")
    out.unlink()

    banner("7) The same with the real opentelemetry-sdk")
    demo_real_otel()


if __name__ == "__main__":
    main()
