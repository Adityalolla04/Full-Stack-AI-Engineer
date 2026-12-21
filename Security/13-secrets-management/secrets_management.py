"""Require injected configuration without printing its value."""


def require_secret(provider, name):
    value = provider.get(name)
    if not isinstance(value, str) or not value.strip():
        raise RuntimeError(f"Required secret {name!r} is not configured")
    return value


synthetic_provider = {"DEMO_SERVICE_KEY": "<synthetic-runtime-value>"}
configured_value = require_secret(synthetic_provider, "DEMO_SERVICE_KEY")
assert configured_value == "<synthetic-runtime-value>"
print("Required configuration is present; its value is withheld.")
