# Input Validation

[Back to Security](../README.md) | [Adjacent local example: input_validation.py](input_validation.py)

## Explanation

Input validation checks that data has the expected type, shape, length, range, and business meaning at a trust boundary. A positive allowlist of acceptable forms is usually easier to reason about than a list of suspicious strings. Validation should be applied consistently on the server even when a client also validates for usability.

## Threat model

Callers may provide malformed, oversized, unexpected, or inconsistent values that trigger errors, bypass business rules, or stress downstream components. Inputs can arrive from browsers, APIs, files, queues, and other services, not only from visible form fields.

## Defensive approach

Define schemas and explicit bounds, reject unexpected structure, and normalize carefully before checking canonical meaning. Keep validation separate from context-specific output encoding and authorization; a well-formed identifier does not prove that the caller may use it. The example permits a small synthetic slug format.

## Trade-offs

Strict validation can reject legitimate international text or future formats if requirements are underspecified. Overly permissive schemas pass ambiguous data downstream, while repeated validation across layers can create inconsistent behavior.

## Failure modes

Blocklists miss variants and do not replace structured parsing. Validating only in the browser, silently truncating values, or checking a different representation than the one later used can create bypasses. Validation never substitutes for parameterized database queries or output encoding.

## Safe practice steps

1. Run the example with the benign accepted and rejected synthetic values.
2. For an owned API, specify type, size, range, normalization, and business rules at each boundary, then test boundary values.
3. Keep validation errors safe and useful without echoing sensitive input or exposing internal implementation details.

## Local example

The adjacent Python file is a small standard-library demonstration using synthetic local data. Run it from this topic folder with Python and the bytecode-cache suppression flag. It makes no network requests and is not a complete production control. Read its assumptions before adapting the idea to an application you own.
