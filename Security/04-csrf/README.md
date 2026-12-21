# CSRF

[Back to Security](../README.md) | [Adjacent local example: csrf.py](csrf.py)

## Explanation

CSRF abuses a browser that automatically attaches a user session to a request. A separate site may cause a victim browser to submit an unwanted state-changing action, even though the attacker cannot read the response. The key distinction is between a request carrying ambient credentials and one intentionally initiated by the application user.

## Threat model

The protected assets are account settings, payments, content changes, and other actions authorized by a cookie-based session. The attacker may control a separate origin and rely on a signed-in browser; cross-origin read restrictions alone do not stop every state-changing request.

## Defensive approach

Require an unpredictable anti-CSRF token tied to the session or request and validate it on every state-changing action. Compare tokens safely, use SameSite cookies as a supporting control, validate Origin or Referer where appropriate, and avoid state changes on safe HTTP methods. Re-authenticate for particularly sensitive actions.

## Trade-offs

Tokens require clients and forms to preserve state and can complicate multi-tab or cross-origin flows. SameSite behavior varies by browser and deployment needs; it should not be the only defense. APIs using explicit non-cookie credentials have a different threat model but still need authorization and careful browser configuration.

## Failure modes

A token that is not checked on every write, is predictable, or is not bound to the correct session can fail silently. XSS can often defeat CSRF protections by making same-origin requests. Treating CORS as CSRF prevention or accepting state changes through GET requests leaves gaps.

## Safe practice steps

1. Run the example to see a generated session token accepted and a different synthetic value rejected.
2. In an owned local application, verify token validation on every state-changing route and confirm reads do not mutate state.
3. Test cookie attributes and origin checks in the browser flows your application actually supports; do not test another person's session.

## Local example

The adjacent Python file is a small standard-library demonstration using synthetic local data. Run it from this topic folder with Python and the bytecode-cache suppression flag. It makes no network requests and is not a complete production control. Read its assumptions before adapting the idea to an application you own.
