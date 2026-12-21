# Grafana

[Back to DevOps](../README.md) · [Offline Grafana dashboard](grafana_dashboard.json)

## In plain language

Grafana turns data from configured sources into dashboards, panels, and alerts. A dashboard gives an operator a view of system behavior, while panels provide focused charts, tables, or status summaries. The data source supplies the measurements; Grafana organizes and presents them.

## How it works and where it helps

A panel combines a query, a visualization, and time-range or variable settings. Dashboards arrange panels to answer a particular operational question, such as whether request volume increased while error rate or latency worsened. Provisioning can make dashboards repeatable and reviewable as files.

Grafana is useful for shared observability and incident response. Dashboards should support investigation rather than attempt to show every possible metric. They are not proof of health by themselves: data source failures, stale values, and misleading aggregations can make a dashboard appear reassuring.

## Trade-offs and failure modes

Too many panels obscure the important signal; poor units or axes can distort interpretation. A dashboard tied to a missing data-source identifier may render empty panels. Alerting on a dashboard query without considering evaluation gaps and notification policy can create false confidence. Broad dashboard permissions may expose data that should be restricted.

## Practice

1. Read the adjacent dashboard JSON and identify its title, data source placeholder, and metric query.
2. Sketch a panel that would help distinguish rising demand from rising failure rate.
3. Explain how you would make an empty or stale data source visible to an operator.
4. Decide which viewers should be able to edit a dashboard versus only inspect it.

## Offline example

The [dashboard JSON](grafana_dashboard.json) is a portable definition sketch with a placeholder local Prometheus data source. It contains no credentials, installs no plugin, starts no Grafana instance, and sends no requests.
