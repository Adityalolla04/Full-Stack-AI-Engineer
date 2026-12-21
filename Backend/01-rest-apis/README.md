# REST APIs

[Back to Backend](../README.md)

## What it is

A REST-style API exposes application data as resources and gives clients a consistent way to read or change them over HTTP. A study session can be represented as a resource with an identity, title, start time, and duration. REST is an architectural style, not a framework or a guarantee that every endpoint follows one exact convention.

## How it works

Clients address resources through URLs, choose an HTTP method that communicates the intended operation, and exchange representations such as JSON. The server interprets the request, checks authorization and business rules, changes state when appropriate, and returns a status plus a representation or an error. Consistent resource names, method semantics, and error shapes make the contract easier to learn and evolve.

## Why and when to use it

REST conventions fit ordinary create, read, update, and delete workflows, especially when multiple kinds of clients need the same data. The uniform interface and HTTP caching semantics are useful, but a resource-oriented shape can require several round trips for a complex screen or return more data than a client needs. Specialized interactions may call for a purpose-built endpoint or a different API style.

## Common failure modes

Common mistakes include using a read method to cause a change, returning success when no resource was created, and making retries create duplicate records. Inconsistent naming, undocumented optional fields, and leaking internal exception text make clients brittle. Treat idempotency as a property of repeated effects and define how duplicate submissions and invalid state transitions behave.

## Study Session API scenario

The Study Session API should let a learner create, retrieve, list, rename, and remove sessions through a predictable resource contract. A web client and calendar client can share that contract, while authorization prevents one learner from changing another learner?s records. The neighboring example simulates these interactions in memory; it does not start a server or send network traffic.

## Practice steps

1. Sketch the resource operations a learner needs and choose an HTTP method for each.
2. Record success and failure outcomes for creating a session, including duplicates and missing data.
3. Decide which operations should be safe to repeat and explain why.
4. Run the neighboring example, then change its fake request sequence and observe the resource state.

## Offline teaching example

Read this guide, then run the neighboring [rest_apis.py](rest_apis.py) script with Python. It uses only the standard library and fake data, remains local to the process, and explains the concept rather than providing a production implementation.
