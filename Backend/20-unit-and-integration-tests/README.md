# Unit and Integration Tests

[Back to Backend](../README.md)

## What it is

A unit test checks a small piece of behavior in isolation, such as a duration conversion. An integration test checks that multiple parts work across a boundary, such as a service interacting with a database adapter. The categories form a spectrum: broader end-to-end tests exercise more system behavior but are slower and operationally more complex.

## How it works

Tests arrange known inputs and state, perform an action, and assert observable results. Unit tests isolate logic with values or controlled collaborators; integration tests use realistic components to verify layer contracts. A useful suite is deterministic, independent of order, and explicit about cleanup. Tests should protect important behavior and include failures, not only restate implementation details.

## Why and when to use it

Fast unit tests provide quick feedback and make edge cases inexpensive. Integration tests catch wiring, persistence, serialization, and configuration mistakes that isolation misses. Excessive mocking can let tests pass while production is broken; slow broad tests discourage frequent runs. Balance fidelity and speed, with a small number of full-system checks for critical journeys.

## Common failure modes

Brittle tests that assert private implementation details break on harmless refactors. Shared mutable fixtures create order-dependent failures; happy-path-only suites miss validation and concurrency problems. A green suite cannot prove there are no bugs, especially when tests share mistaken assumptions. Flaky timing, real network dependencies, and forgotten cleanup also reduce trust.

## Study Session API scenario

Unit tests can verify a duration formatter and request validator at boundaries. An integration test can create a session through the service layer, retrieve it through persistence, and verify its representation; an API contract test checks status and errors. The neighboring script uses Python?s standard-library test framework and in-memory components, with no external service or persistent database.

## Practice steps

1. Choose a pure rule and write normal, boundary, and invalid-input expectations.
2. Pick one service/storage interaction that needs an integration test.
3. Keep data isolated and avoid test order, real time, or network dependencies.
4. Run the neighboring suite, change a behavior, and confirm a relevant test fails.

## Offline teaching example

Read this guide, then run the neighboring [unit_and_integration_tests.py](unit_and_integration_tests.py) script with Python. It uses only the standard library and fake data, remains local to the process, and explains the concept rather than providing a production implementation.
