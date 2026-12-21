# Prometheus

[Back to DevOps](../README.md) · [Offline Prometheus configuration](prometheus.yaml)

## In plain language

Prometheus collects numeric measurements as time series: a metric name, a set of labels, and timestamped values. It commonly scrapes instrumented endpoints at intervals, stores samples locally, and offers a query language for exploring trends and alert conditions.

## How it works and where it helps

Targets are discovered or statically listed, then scraped for metrics. Labels make series filterable, while queries can aggregate or compare values over time. Recording and alerting rules can summarize signals or notify another system. Prometheus is useful for service health, request rates, latency distributions, and resource utilization when metrics are designed with operational questions in mind.

Metrics are not a replacement for logs or traces. They show aggregate behavior efficiently but usually do not contain the full context of an individual request. A carefully designed metric set can answer whether a system is healthy without producing an unbounded number of unique time series.

## Trade-offs and failure modes

High-cardinality labels, such as user IDs or arbitrary URLs, can create huge storage and memory costs. Missing targets may indicate either a scrape problem or a real service failure. Short retention increases resolution of recent incidents but limits historical comparison. Alert rules that are noisy, unactionable, or insensitive to user impact train operators to ignore them.

## Practice

1. Identify the scrape interval and local target in the example.
2. Propose a small set of measurements for request volume, errors, and latency without labeling by unique user.
3. Explain how a missing scrape differs from a measured zero.
4. Design an alert with a duration and an actionable response rather than alerting on every transient sample.

## Offline example

The [Prometheus configuration](prometheus.yaml) lists only a loopback scrape target. It is a static configuration sample; it does not start Prometheus or reach a cloud endpoint.
