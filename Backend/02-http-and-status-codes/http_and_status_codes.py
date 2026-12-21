"""Compare common HTTP outcomes using fake Study Session API responses."""

STATUS_MEANINGS = {
    200: "OK: request succeeded",
    201: "Created: a resource now exists",
    202: "Accepted: work was accepted but is not complete",
    204: "No Content: succeeded without a response body",
    400: "Bad Request: request cannot be processed as sent",
    401: "Unauthorized: valid authentication is missing",
    403: "Forbidden: identity is known but access is denied",
    404: "Not Found: requested resource does not exist",
    429: "Too Many Requests: caller exceeded a limit",
    503: "Service Unavailable: a temporary dependency problem",
}


def describe_response(status, retryable=False):
    meaning = STATUS_MEANINGS.get(status, "Unlisted status")
    category = "success" if 200 <= status < 300 else "error"
    if category == "success":
        client_action = "use the successful response"
    elif status == 401:
        client_action = "authenticate, then retry"
    elif status == 403:
        client_action = "show access denied; do not retry unchanged"
    elif status == 404:
        client_action = "show that the resource was not found"
    elif status == 429:
        client_action = "respect retry guidance" if retryable else "wait before retrying"
    elif status >= 500:
        client_action = "retry with backoff" if retryable else "report a temporary failure"
    else:
        client_action = "correct the request"
    return {"category": category, "meaning": meaning, "client_action": client_action}


def main():
    examples = [(201, False), (401, False), (403, False), (404, False), (429, True), (503, True)]
    for status, retryable in examples:
        print(f"{status}: {describe_response(status, retryable)}")


if __name__ == "__main__":
    main()
