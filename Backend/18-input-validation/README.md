# Input Validation

[Back to Backend](../README.md)

## What it is

Input validation checks whether incoming data has the expected shape, type, range, and business meaning before use. Validation differs from authorization: a valid request can still be forbidden. It also differs from output encoding, which helps safely present data in another context such as HTML or SQL.

## How it works

The API parses requests within bounded size and format limits, validates fields and cross-field rules, then applies domain and ownership checks before changing state. Clear errors identify fields to correct without echoing unsafe internal details. Database constraints should reinforce important invariants because data can enter through other code paths and requests can race.

## Why and when to use it

Early, explicit validation improves feedback and prevents invalid data spreading. Overly strict rules reject legitimate names or future formats, while permissive rules allow ambiguity. Keep validation consistent but near the domain rules it protects. Client-side checks are convenient but never the server?s security boundary.

## Common failure modes

Failures include checking only that a field exists, trusting client type declarations, accepting unbounded strings or numbers, and validating one format while downstream code interprets another. Rejecting unusual legitimate Unicode frustrates users. A request can pass field checks yet violate ownership, uniqueness, or capacity after concurrent changes.

## Study Session API scenario

When a learner creates a Study Session, the API validates a usable title, bounded duration, and optional note size, then checks permission and database constraints. Domain rules also decide whether the time conflicts with another commitment. The neighboring script validates fake dictionaries without writing data.

## Practice steps

1. List shape, size, range, and cross-field rules for session creation.
2. Separate validation from authentication, authorization, and consistency failures.
3. Decide how to handle blank titles, long notes, booleans as numbers, and unknown fields.
4. Run the examples and add a boundary case before accepting a request.

## Offline teaching example

Read this guide, then run the neighboring [input_validation.py](input_validation.py) script with Python. It uses only the standard library and fake data, remains local to the process, and explains the concept rather than providing a production implementation.
