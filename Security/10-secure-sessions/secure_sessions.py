"""Represent safe defaults for a browser session cookie."""

from dataclasses import dataclass


@dataclass(frozen=True)
class CookiePolicy:
    secure: bool = True
    httponly: bool = True
    samesite: str = "Lax"
    path: str = "/"
    domain: str = ""


def policy_is_safe(policy):
    return (
        policy.secure
        and policy.httponly
        and policy.samesite in {"Lax", "Strict"}
        and policy.path == "/"
        and not policy.domain
    )


policy = CookiePolicy()
assert policy_is_safe(policy)
print("Session cookie policy is Secure, HttpOnly, SameSite=Lax, and host-only.")
