# Security

This section introduces defensive application-security concepts through short explanations and runnable, standard-library Python examples. The first 20 numbered folders form the complete scope of this learning path. Each topic README describes the concept and links to its adjacent example file; the examples use only synthetic, local data and do not contact network services.

## Overall threat model

Assume an application accepts input from users and other services, runs with some authority, stores or processes data, and depends on a browser, operating system, deployment platform, and third-party components. Threats include unauthorized access, unsafe interpretation of data, credential or session exposure, untrusted outbound destinations, resource exhaustion, and malicious or compromised dependencies. The appropriate boundary differs by feature: browser protections do not replace server authorization, and a valid identity does not imply permission for every action.

These lessons are intended for learning and systems you own or are explicitly authorized to assess. They are not instructions to probe public services. No example performs network requests, uses real credentials, supplies exploit payloads, or automates offensive testing. In particular, the penetration-testing topic demonstrates local authorization tests only.

## Defensive approach

Start with assets, trust boundaries, and the security objective for each data flow. Prefer established framework and platform controls, restrictive defaults, explicit allowlists, parameterized data access, least privilege, and layered validation. Make security decisions at the server or resource boundary; treat browser controls, model instructions, scanners, and headers as supporting layers rather than substitutes for authorization. Add focused tests and observable, privacy-conscious monitoring, then review controls as the system changes.

The Python examples are intentionally small illustrations. They use the standard library, synthetic data, and local logic or an in-memory database. They are not production frameworks, complete protocol implementations, vulnerability scanners, or substitutes for security review. Some examples deliberately show only one layer: for instance, JWT claim checks do not verify a token signature, and a URL allowlist does not make a real outbound connection safe by itself.

## Trade-offs and limits

Security controls can add latency, operational cost, maintenance, and user friction. Strict policies may affect compatibility; distributed state and key rotation introduce lifecycle work; automated scanners can miss design flaws or report false positives. Select controls based on the threat model and risk tolerance, document exceptions, and test both expected use and safe denial. A passing demo or test suite is evidence for one narrow behavior, not proof of overall security.

## Common failure modes

Do not treat input validation as output encoding, CORS as authorization, hashing as encryption, or a signed JWT as an encrypted token. Do not copy sample settings without understanding proxies, browser behavior, key ownership, or deployment topology. Avoid logging tokens and secrets, relying only on client-side checks, broad wildcard permissions, unsafe fallbacks, and unreviewed security findings. Reassess transitive dependencies, redirects, and alternate application paths rather than validating only the happy path.

## Safe practice steps

1. Read the topic explanation and identify the asset and trust boundary it addresses.
2. Run the linked example locally with Python and the bytecode-cache suppression flag; use no real service, account, token, or user data.
3. Explain the assumption each example makes, then write a local test for one allowed case and one safely denied case.
4. Apply any adaptation only to a system you own or have explicit permission to assess; use staging and synthetic fixtures for security tests.
5. Consult current framework, platform, and protocol guidance before production use, and arrange appropriate review for high-impact changes.

## Concept index

| # | Concept | Explanation | Local example |
|---|---|---|---|
| 1 | OWASP Top 10 | [Read the topic](01-owasp-top-10/README.md) | [Python example](01-owasp-top-10/owasp_top_10.py) |
| 2 | SQL Injection | [Read the topic](02-sql-injection/README.md) | [Python example](02-sql-injection/sql_injection.py) |
| 3 | XSS | [Read the topic](03-xss/README.md) | [Python example](03-xss/xss.py) |
| 4 | CSRF | [Read the topic](04-csrf/README.md) | [Python example](04-csrf/csrf.py) |
| 5 | CORS | [Read the topic](05-cors/README.md) | [Python example](05-cors/cors.py) |
| 6 | SSRF | [Read the topic](06-ssrf/README.md) | [Python example](06-ssrf/ssrf.py) |
| 7 | HTTPS and TLS | [Read the topic](07-https-and-tls/README.md) | [Python example](07-https-and-tls/https_and_tls.py) |
| 8 | Hashing and Encryption | [Read the topic](08-hashing-and-encryption/README.md) | [Python example](08-hashing-and-encryption/hashing_and_encryption.py) |
| 9 | Password Hashing | [Read the topic](09-password-hashing/README.md) | [Python example](09-password-hashing/password_hashing.py) |
| 10 | Secure Sessions | [Read the topic](10-secure-sessions/README.md) | [Python example](10-secure-sessions/secure_sessions.py) |
| 11 | JWT Security | [Read the topic](11-jwt-security/README.md) | [Python example](11-jwt-security/jwt_security.py) |
| 12 | OAuth Security | [Read the topic](12-oauth-security/README.md) | [Python example](12-oauth-security/oauth_security.py) |
| 13 | Secrets Management | [Read the topic](13-secrets-management/README.md) | [Python example](13-secrets-management/secrets_management.py) |
| 14 | IAM and Least Privilege | [Read the topic](14-iam-and-least-privilege/README.md) | [Python example](14-iam-and-least-privilege/iam_and_least_privilege.py) |
| 15 | Security Headers and CSP | [Read the topic](15-security-headers-and-csp/README.md) | [Python example](15-security-headers-and-csp/security_headers_and_csp.py) |
| 16 | Rate Limiting and DDoS | [Read the topic](16-rate-limiting-and-ddos/README.md) | [Python example](16-rate-limiting-and-ddos/rate_limiting_and_ddos.py) |
| 17 | Input Validation | [Read the topic](17-input-validation/README.md) | [Python example](17-input-validation/input_validation.py) |
| 18 | Dependency Scanning | [Read the topic](18-dependency-scanning/README.md) | [Python example](18-dependency-scanning/dependency_scanning.py) |
| 19 | Penetration Testing | [Read the topic](19-penetration-testing/README.md) | [Python example](19-penetration-testing/penetration_testing.py) |
| 20 | Prompt Injection | [Read the topic](20-prompt-injection/README.md) | [Python example](20-prompt-injection/prompt_injection.py) |

The examples do not require third-party packages. Run each from its topic folder, and do not interpret a successful local demonstration as an assessment of any deployed system.
