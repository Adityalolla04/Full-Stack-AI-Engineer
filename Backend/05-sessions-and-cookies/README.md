# Sessions and Cookies

[Back to Backend](../README.md)

## What it is

A session is server-managed state associated with a client across requests. A cookie is a browser-managed item automatically sent to a matching site. A common design stores session data on the server and places only an unpredictable session identifier in the cookie, instead of exposing the whole session in the browser.

## How it works

After login, the server creates a session record and sends a cookie containing its identifier. Later requests return the cookie, and the server looks up the session and checks status and expiry. Secure, HttpOnly, SameSite, path, and expiry attributes influence browser behavior. The server can invalidate a session by removing its record.

## Why and when to use it

Server-side sessions make revocation and server-controlled state practical, but require shared storage or routing across instances. Cookies simplify browser transport while raising cross-site request forgery considerations. Rotate session identifiers after login or privilege changes, and decide how expiry, logout, concurrent devices, and storage failure work.

## Common failure modes

Failures include reusing an identifier across login, omitting secure cookie attributes, storing secrets in readable cookies, logging session IDs, and forgetting to invalidate records on logout. Cookie attributes do not replace authorization or CSRF defenses. Stale sessions and inconsistent shared storage can make users appear unpredictably signed out.

## Study Session API scenario

A learner signs into the Study Session web application and receives a cookie that refers to a server-side session. Each request resolves the learner identity before checking access to a session. Logout invalidates the server record and asks the browser to discard its cookie. The neighboring script models this lifecycle in a local dictionary; it does not create browser cookies or secure a real application.

## Practice steps

1. Trace browser requests through login, authenticated lookup, and logout.
2. Explain each cookie attribute and what it does not protect.
3. Choose behavior for rotation, expiry, logout, and a session-store outage.
4. Run the in-memory model and observe why rotating an identifier after login matters.

## Offline teaching example

Read this guide, then run the neighboring [sessions_and_cookies.py](sessions_and_cookies.py) script with Python. It uses only the standard library and fake data, remains local to the process, and explains the concept rather than providing a production implementation.
