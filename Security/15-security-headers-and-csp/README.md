# Security Headers and Content Security Policy

[Back to Security](../README.md) | [Adjacent local example: security_headers_and_csp.py](security_headers_and_csp.py)

## Explanation

Security response headers let a server ask browsers to apply additional protections. Content Security Policy (CSP) constrains where selected content may load from and can reduce the impact of some injection mistakes. Headers are defense in depth: they do not replace safe rendering, access control, or correct TLS configuration.

## Threat model

A browser may interpret injected content, frame a sensitive page, infer content types incorrectly, or disclose referrer information. The protected assets are page integrity, user confidence, and browser-managed data.

## Defensive approach

Set a narrowly scoped CSP, prefer per-response nonces or hashes over broad inline-script allowances, and use directives such as object-src and frame-ancestors deliberately. Add appropriate content-type and referrer policies, and deploy HSTS only for domains that are ready for HTTPS. Start CSP in report-only mode in a controlled environment before enforcement.

## Trade-offs

A strict CSP can block legitimate analytics, widgets, or inline code and requires inventory of dependencies. Nonces need to be unique per response and consistently applied. Some headers have browser-specific support or deployment prerequisites.

## Failure modes

Broad source wildcards, unsafe-inline allowances, static nonces, and an overly permissive script policy weaken CSP. Sending a header from a misconfigured proxy or applying HSTS before all subdomains support HTTPS can create outages. A header does not neutralize unsafe server output.

## Safe practice steps

1. Run the example to review its local header policy; it does not serve a page or contact a browser.
2. Inventory required script and framing behavior for an application you own and trial CSP report-only in staging.
3. Check final headers at the actual TLS-terminating edge and verify that no nonce or sensitive response value is reused or logged unnecessarily.

## Local example

The adjacent Python file is a small standard-library demonstration using synthetic local data. Run it from this topic folder with Python and the bytecode-cache suppression flag. It makes no network requests and is not a complete production control. Read its assumptions before adapting the idea to an application you own.
