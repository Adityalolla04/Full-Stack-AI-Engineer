# OAuth 2.0

[Back to Backend](../README.md)

## What it is

OAuth 2.0 is an authorization framework that lets a user grant a client limited access to a resource hosted by another service. It is not, by itself, a login or identity protocol. OpenID Connect adds an identity layer on top of OAuth 2.0 when an application needs to authenticate a user and learn who they are.

## How it works

In a common authorization-code flow, the client sends the user to an authorization server, the user reviews consent, and the server redirects back with a short-lived code. The client exchanges that code through a protected channel for a scoped access token. Modern public clients use Proof Key for Code Exchange to bind the exchange to the original transaction; the client also checks a one-time state value against cross-site request forgery.

## Why and when to use it

Delegated access avoids asking users to share a third-party password with an application and supports narrow, revocable grants. The flow brings extra components, redirects, token storage, consent design, and failure cases. Appropriate flows vary by server-side, native, and browser client. Use a provider?s maintained client library and current guidance rather than inventing the protocol.

## Common failure modes

Failures include accepting a response without matching its state, reusing an authorization code, asking for excessive scopes, mixing up access and identity tokens, and exposing a client secret in a public application. Weak redirect URI validation can leak codes. Successful authorization also does not mean the user may access every local resource.

## Study Session API scenario

A learner may connect a calendar account so the Study Session service can add sessions to it. The learner reviews a narrow calendar-writing permission, returns after consent, and can later disconnect access. The neighboring script models a fake one-use code exchange and state check entirely in memory; it does not contact a provider or implement OAuth or OpenID Connect.

## Practice steps

1. Draw the user, client, authorization server, and resource server for the calendar connection.
2. Choose the minimum scope and explain how the learner revokes access.
3. Describe how state, a one-time code, and PKCE protect different parts of the flow.
4. Run the fake exchange and identify real protocol and transport protections it lacks.

## Offline teaching example

Read this guide, then run the neighboring [oauth_2_0.py](oauth_2_0.py) script with Python. It uses only the standard library and fake data, remains local to the process, and explains the concept rather than providing a production implementation.
