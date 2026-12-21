# Nginx Reverse Proxy

[Back to DevOps](../README.md) · [Offline Nginx configuration](nginx_reverse_proxy.conf)

## In plain language

A reverse proxy accepts requests on behalf of one or more backend services and forwards them to an upstream. Nginx can route by hostname or path, add or forward headers, terminate TLS, and serve static content. Clients see the proxy as the public-facing endpoint rather than connecting directly to each application process.

## How it works and where it helps

Nginx listens on configured addresses and ports, matches a server and location, then handles or proxies the request. Forwarded headers can communicate the original host and client context to an upstream. The proxy can centralize request limits, access logging, TLS policy, and path routing for a small service group.

This is useful for a local development gateway or a controlled edge layer. It does not automatically make the upstream secure, and other products may be a better fit for service discovery, dynamic routing, or managed global traffic.

## Trade-offs and failure modes

An incorrect path rewrite can break backend routing. Missing or spoofable forwarded headers can cause the application to misidentify a client or scheme. Timeouts that are too short interrupt slow requests, while excessively long timeouts tie up connections. A proxy health endpoint can succeed even when the backend is down. Binding to a public interface or enabling an unintended upstream can expose services.

## Practice

1. Trace how a request to the API location in the configuration would reach its upstream.
2. Explain why the health response does not test the upstream's availability.
3. Identify which listener and upstream addresses are intentionally local-only.
4. List the TLS, timeout, logging, and health-check decisions needed before adapting a proxy configuration.

## Offline example

The [Nginx configuration](nginx_reverse_proxy.conf) listens on loopback and proxies only to a loopback placeholder upstream. It is a static example; it starts no server and contacts no external host.
