"""Fake OAuth authorization-code lifecycle; no browser, provider, or network calls."""


class FakeAuthorizationServer:
    def __init__(self):
        self.codes = {"fake-code-42": ("learner-demo", "fake-pkce-verifier")}

    def exchange_once(self, code, verifier):
        grant = self.codes.pop(code, None)
        if grant is None:
            return {"error": "invalid_or_reused_code"}
        learner_id, expected_verifier = grant
        if verifier != expected_verifier:
            return {"error": "pkce_check_failed"}
        return {"access_token": "fake-access-token", "subject": learner_id, "scope": "calendar.write"}


def main():
    expected_state = "fake-state-123"
    response = {"code": "fake-code-42", "state": "fake-state-123"}
    if response["state"] != expected_state:
        print("Reject authorization response: state mismatch")
        return
    provider = FakeAuthorizationServer()
    print("State matched; a real client would securely exchange the one-use code.")
    print(provider.exchange_once(response["code"], "fake-pkce-verifier"))
    print("Replay attempt:", provider.exchange_once(response["code"], "fake-pkce-verifier"))
    print("DEMO ONLY: no OAuth/OIDC protocol, consent screen, transport, or real token is implemented.")


if __name__ == "__main__":
    main()
