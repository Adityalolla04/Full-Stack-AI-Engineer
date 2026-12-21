# CORS

[Back to Security](../README.md) | [Adjacent local example: cors.py](cors.py)

## Explanation

CORS is a browser-enforced policy that lets a server describe which web origins may read selected responses. An origin is the scheme, host, and port tuple. CORS is not authentication, authorization, a firewall, or a restriction on non-browser clients that can send requests directly.

## Threat model

The concern is an untrusted web origin attempting to read data from a service in a victim browser, especially when the browser includes credentials. The assets are user-specific responses and actions; the server must still verify identity and permission for every request.

## Defensive approach

Configure an explicit allowlist of exact origins, methods, and headers required by the application. If responses vary by origin, emit the appropriate cache variation metadata. Permit credentials only for deliberately trusted origins, and keep authentication and authorization on the server. The local example accepts one exact HTTPS origin and makes no network request.

## Trade-offs

A strict allowlist is safer but needs maintenance when trusted front ends change. Broad patterns are convenient yet easy to misconfigure, and permissive preflight rules can expose more functionality than intended. CORS adds browser behavior; it does not make an otherwise public endpoint private.

## Failure modes

Reflecting any supplied origin, accepting untrusted subdomains, or confusing an origin with a URL path can widen access. Wildcard origins cannot be combined with credentialed browser reads, but related allowlist mistakes remain common. Passing CORS tests does not demonstrate that direct requests are authorized.

## Safe practice steps

1. Run the exact-origin checks in the adjacent example.
2. List the real browser origins, methods, headers, and credential needs for an application you own, then allow only those.
3. Verify that server-side authorization still denies unauthorized users and that caches do not mix origin-specific responses.

## Local example

The adjacent Python file is a small standard-library demonstration using synthetic local data. Run it from this topic folder with Python and the bytecode-cache suppression flag. It makes no network requests and is not a complete production control. Read its assumptions before adapting the idea to an application you own.
