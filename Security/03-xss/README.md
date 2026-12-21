# XSS

[Back to Security](../README.md) | [Adjacent local example: xss.py](xss.py)

## Explanation

Cross-site scripting happens when untrusted content reaches a browser context where it is interpreted as markup or executable behavior. It can expose page data, impersonate user actions, or alter what a user sees. Prevention depends on the exact output context: HTML text, an attribute, a URL, JavaScript, and CSS need different handling.

## Threat model

The attacker controls content that is stored, reflected, or assembled in the client. A victim browser renders the application with its authority, so exposed assets can include page content, account actions, and accessible session state. HttpOnly cookies reduce one avenue of theft but do not prevent an attacker from acting through a vulnerable page.

## Defensive approach

Prefer framework templates with context-aware auto-escaping. Encode untrusted text for its destination; if rich HTML is a product requirement, use a maintained sanitizer with a narrow allowlist. Add a restrictive Content Security Policy as defense in depth and avoid unsafe DOM sinks. The example encodes one synthetic string for an HTML text context only.

## Trade-offs

Encoding is context-specific and can make intended rich formatting appear as text. Sanitization requires maintenance and careful policy choices. A strict CSP can limit impact but may require changes to legitimate scripts and does not make unsafe rendering correct.

## Failure modes

HTML escaping is not a universal encoder for JavaScript, CSS, or URL contexts. Sanitizing and then modifying content can invalidate the result, while client-side code can bypass safe templates through unsafe DOM APIs. A CSP that is broad or report-only forever may give a false sense of protection.

## Safe practice steps

1. Use harmless synthetic text and inspect the encoded output without putting it into a live website.
2. Identify the output context for each user-controlled field and use the matching framework encoder or a vetted sanitizer.
3. Test stored and reflected rendering in an isolated application, then confirm that CSP is an additional layer rather than the primary fix.

## Local example

The adjacent Python file is a small standard-library demonstration using synthetic local data. Run it from this topic folder with Python and the bytecode-cache suppression flag. It makes no network requests and is not a complete production control. Read its assumptions before adapting the idea to an application you own.
