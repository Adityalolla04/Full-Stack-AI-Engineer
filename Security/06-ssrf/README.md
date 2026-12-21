# SSRF

[Back to Security](../README.md) | [Adjacent local example: ssrf.py](ssrf.py)

## Explanation

SSRF occurs when a server makes a request using a destination that an untrusted caller can influence. Because the request originates from the server environment, an unsafe fetcher may reach internal services, metadata endpoints, or other destinations unavailable to the caller directly. URL validation is one layer, not a complete network boundary.

## Threat model

The attacker controls a URL or part of a destination used by an image importer, webhook checker, document converter, or similar feature. The protected assets include private services, cloud identity material, and internal network availability.

## Defensive approach

Prefer a strict allowlist of required scheme, host, and port; parse URLs with a real URL parser and reject credentials or unexpected forms. Resolve and validate addresses at connection time, re-check each redirect, and enforce outbound network policy so private and metadata ranges are unreachable. The example only validates a synthetic URL and never opens a socket.

## Trade-offs

Allowlisting is robust when destinations are known but can make integrations less flexible. DNS, IPv6, proxies, and redirects complicate safe validation; network egress controls add operational work but provide an important second barrier.

## Failure modes

Substring checks can confuse hostnames, and a validated URL can resolve differently later. An allowed server may redirect to a disallowed destination, while alternate address forms and proxy settings can bypass assumptions. Checking a URL string alone does not establish where a connection will go.

## Safe practice steps

1. Run the local allowlist checks and confirm that no request is performed.
2. For a feature you own, inventory the intended outbound destinations and document redirects, DNS, proxy, and address-range policy.
3. Test only with a local mock or explicitly authorized test service; enforce egress limits outside the application as well.

## Local example

The adjacent Python file is a small standard-library demonstration using synthetic local data. Run it from this topic folder with Python and the bytecode-cache suppression flag. It makes no network requests and is not a complete production control. Read its assumptions before adapting the idea to an application you own.
