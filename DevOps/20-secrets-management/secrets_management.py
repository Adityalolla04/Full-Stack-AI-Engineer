"""Demonstrate secret references and authorization without secret values."""


SECRET_METADATA = {"service-api-key": {"owner": "learning-service"}}
POLICIES = {"learning-service": {"service-api-key"}}


def request_secret_name(workload, secret_name):
    allowed = secret_name in POLICIES.get(workload, set())
    return {"name": secret_name, "authorized": allowed, "value": "<redacted>"}


def main():
    result = request_secret_name("learning-service", "service-api-key")
    print(f"Secret reference: {result['name']}")
    print(f"Authorized: {result['authorized']}")
    print(f"Value shown: {result['value']}")
    print(f"Metadata only: {SECRET_METADATA[result['name']]}")
    print("No credential value exists in this simulation.")


if __name__ == "__main__":
    main()
