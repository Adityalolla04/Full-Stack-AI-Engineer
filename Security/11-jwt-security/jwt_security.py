"""Check claims policy after signature verification by a trusted JWT library."""


def claims_follow_policy(claims, now, expected_issuer, expected_audience):
    if claims.get("iss") != expected_issuer:
        return False
    audience = claims.get("aud")
    if audience != expected_audience and not (
        isinstance(audience, list) and expected_audience in audience
    ):
        return False
    for name in ("exp", "iat"):
        if type(claims.get(name)) is not int:
            return False
    if claims["exp"] <= now or claims["iat"] > now:
        return False
    if "nbf" in claims:
        if type(claims["nbf"]) is not int or claims["nbf"] > now:
            return False
    return True


now = 1_800_000_000
verified_claims = {
    "iss": "https://identity.example.test",
    "aud": "sample-api",
    "iat": now - 60,
    "exp": now + 300,
}
assert claims_follow_policy(
    verified_claims, now, "https://identity.example.test", "sample-api"
)
assert not claims_follow_policy(
    verified_claims, now, "https://identity.example.test", "other-api"
)
print("Synthetic issuer, audience, and time claims meet the configured policy.")
