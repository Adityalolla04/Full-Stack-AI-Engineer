# Routing and API Integration

[Back to React](../README.md) · [Example](routing_and_api_integration.tsx)

## Connecting screens, URLs, and data

Routing maps a browser URL to the screen the user should see. A route can include parameters, such as a document identifier, and nested routes can share parts of a page such as navigation. Links should express navigation so browser history, keyboard use, and direct linking behave as expected. A route must also work when a user opens it directly or reloads the page; the production server needs to serve the application entry point for client-side routes.

API integration adds data that arrives asynchronously. A screen should distinguish loading, success, empty results, and errors instead of assuming that data exists immediately. Requests may fail, be canceled, or finish after the user has navigated to a different record. The interface should avoid showing stale results and should make retry or recovery possible where appropriate. Authentication and authorization remain server responsibilities: hiding a route in the client does not prevent someone from making a direct request.

## Choosing where information belongs

Put durable, shareable state such as a selected document or search filter in the URL when that helps people bookmark or share the view. Keep temporary interaction details, such as an open menu, local to the interface. A data-fetching library may provide caching, retries, and request coordination, but introduces a dependency and conventions; a small request can use a simpler approach if its lifecycle and edge cases remain clear.

A common mistake is testing navigation only by clicking through the app and forgetting direct reloads. Another is treating a hidden link or route as security, or failing to handle a request that completes after its screen is no longer relevant.

## A document library

Imagine a library where someone opens a document from a list and shares its detail URL. The route identifies the document, the screen fetches its data, and a direct reload reaches the same detail view. If the document is unavailable or access has expired, the interface explains that outcome instead of showing an unrelated prior response.

## Practice

Map the list, detail, sign-in, and not-found routes for a small application. Decide which values belong in the URL and which can remain local. Describe loading, empty, error, and access-denied outcomes, then trace what should happen when a slower request finishes after navigation. Compare your request lifecycle with the adjacent example, then plan how the route supplies its document identifier and supports a direct reload.

Further reading: [React roadmap reference](https://algomaster.io/roadmaps/react). The explanations and exercises here are original study notes.
