"""Policy-only JWT teaching example. It does NOT verify signatures or authenticate."""

EXPECTED_ISSUER = "https://identity.example.invalid"
EXPECTED_AUDIENCE = "study-session-api"


def validate_demo_claims(claims, now):
    """Check selected fake claims; cryptographic token verification is omitted."""
    if claims.get("iss") != EXPECTED_ISSUER:
        return False, "wrong issuer"
    audience = claims.get("aud")
    if EXPECTED_AUDIENCE not in (audience if isinstance(audience, list) else [audience]):
        return False, "wrong audience"
    if not isinstance(claims.get("exp"), int) or claims["exp"] <= now:
        return False, "expired or invalid expiry"
    if not claims.get("sub"):
        return False, "missing subject"
    return True, "claims pass this limited policy check"


def main():
    print("DEMO ONLY: a claims dictionary is not a JWT and is not proof of identity.")
    samples = [
        {"iss": EXPECTED_ISSUER, "aud": EXPECTED_AUDIENCE, "sub": "learner-demo", "exp": 5000},
        {"iss": EXPECTED_ISSUER, "aud": "other-api", "sub": "learner-demo", "exp": 5000},
        {"iss": EXPECTED_ISSUER, "aud": EXPECTED_AUDIENCE, "sub": "learner-demo", "exp": 900},
    ]
    for claims in samples:
        print(validate_demo_claims(claims, now=1000))
    print("Production needs a maintained JWT library, signature/key checks, and authorization.")


if __name__ == "__main__":
    main()
