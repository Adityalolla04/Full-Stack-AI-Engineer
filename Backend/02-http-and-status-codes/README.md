# HTTP and Status Codes

[Back to Backend](../README.md)

## What it is

HTTP is the request-and-response protocol used by browsers, mobile applications, and services to communicate. A request carries a method, target, headers, and sometimes a body; a response carries a status, headers, and sometimes a body. Status codes summarize outcomes, while headers add metadata such as content type, caching policy, and retry guidance.

## How it works

A client sends a request and the server returns a response whose status belongs to a broad class: success, redirection, client error, or server error. The exact code distinguishes useful cases: a created resource differs from an accepted task, missing authentication differs from insufficient permission, and a rate limit differs from a temporary outage. The response body should add detail without contradicting the status.

## Why and when to use it

Standard HTTP meanings let generic clients, proxies, and observability tools behave sensibly without learning each application?s private vocabulary. The standard offers many choices, and nearby codes can be subtle, so consistency and documentation matter more than obscure precision. Clients should not infer success from a message string or treat every non-success as the same failure.

## Common failure modes

A frequent mistake is returning generic success when the server rejected the operation, or using an authentication error for a signed-in user who lacks access. Temporary server failure for permanent invalid input can trigger pointless retries. Keep error responses stable, avoid exposing stack traces, and distinguish retryable conditions from requests the client must correct.

## Study Session API scenario

In the Study Session API, creation should communicate that a new session now exists, while a missing session should not look like a server outage. An unauthenticated request and a signed-in learner who does not own the record are distinct cases. A temporary calendar dependency outage should be described as temporary so the client can offer a measured retry.

## Practice steps

1. Classify creation, missing session, malformed duration, missing identity, denied ownership, rate limit, and temporary outage.
2. For each outcome, decide whether the client retries, changes its request, or asks the learner to sign in.
3. Design a stable error response and explain which details must remain private.
4. Run the neighboring example and compare the meanings of its sample responses.

## Offline teaching example

Read this guide, then run the neighboring [http_and_status_codes.py](http_and_status_codes.py) script with Python. It uses only the standard library and fake data, remains local to the process, and explains the concept rather than providing a production implementation.
