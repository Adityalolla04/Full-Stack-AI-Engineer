# OAuth Security

[Back to Security](../README.md) | [Adjacent local example: oauth_security.py](oauth_security.py)

## Explanation

OAuth 2.0 delegates authorization to an authorization server and issues access tokens for selected resources. It is not, by itself, an authentication protocol; OpenID Connect adds identity claims and its own validation rules. Correct redirect handling and transaction binding are essential throughout the flow.

## Threat model

An attacker may try to substitute an authorization response, exploit an overly broad redirect, steal a code or token, or trick a client into accepting an identity or permission it did not request. Assets include user authorization, client registrations, and access to protected APIs.

## Defensive approach

Use Authorization Code with PKCE for browser and native public clients, bind requests and callbacks with a one-time state value, and validate exact registered redirect URIs. Request narrow scopes, protect refresh tokens, and validate OIDC issuer, audience, nonce, and signature when using identity. The example checks state and a PKCE challenge locally without contacting an authorization server.

## Trade-offs

PKCE and state add transaction bookkeeping but reduce code interception and response substitution risk. Strict redirect registrations constrain deployment flexibility. Refresh-token rotation and revocation add server-side state and operational requirements.

## Failure modes

Open redirects, missing state checks, weak redirect matching, tokens in browser storage, or broad scopes undermine the flow. A successful OAuth authorization does not automatically prove the user's identity; mixing authorization and authentication assumptions creates account-linking risks.

## Safe practice steps

1. Run the local state and PKCE consistency example; it creates no authorization or network request.
2. For an application you own, use a provider-supported client library and test callback errors, exact redirect matching, state replay, and scope boundaries.
3. Keep client secrets out of public clients and never use production accounts or tokens in local exercises.

## Local example

The adjacent Python file is a small standard-library demonstration using synthetic local data. Run it from this topic folder with Python and the bytecode-cache suppression flag. It makes no network requests and is not a complete production control. Read its assumptions before adapting the idea to an application you own.
