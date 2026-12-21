# Testing and Error Handling

[Back to React](../README.md) · [Example](testing_and_error_handling.tsx)

## Verifying what people experience

UI tests are most useful when they check what a person can observe and do: find a control by its accessible name, enter information, activate an action, and confirm the resulting screen. Component tests can cover a focused interaction; integration tests can exercise several components and a request boundary; end-to-end tests can check a broader journey in a browser. These layers have different costs, so the goal is to cover important behavior without making every change depend on a slow, fragile full-app test.

Failures need their own handling path. A rejected request should be represented in the interface with useful feedback and, where possible, a retry. React error boundaries catch errors thrown while rendering descendants, but they do not catch every failure: event-handler errors, asynchronous callbacks, and server-side rendering errors need their own handling. This is why testing only the initial successful render misses important behavior.

## Reliable tests and recovery

Tests based on roles, labels, and visible results tend to survive internal refactoring better than tests that inspect component state or implementation details. Avoid using snapshots as a substitute for checking meaningful behavior. Network responses can be controlled in a test so success, delays, rejection, and retry paths are repeatable. Accessibility behaviors such as keyboard submission and focus movement deserve the same attention as pointer interactions.

A common mistake is assuming an error boundary handles a failed fetch, or asserting how a component is implemented instead of what the user sees. Another is testing only a success path, leaving loading, empty, and recovery states unexamined.

## Adding a study session

After someone submits a session, a useful test can verify that the form is accessible, submission updates the visible total, and an API failure produces an explanation and a retry path. A separate keyboard interaction checks that the same task does not depend on a mouse.

## Practice

Write a short set of user-facing scenarios for adding a session, including keyboard submission, a delayed response, an expired sign-in, and a network failure followed by retry. For each, describe the screen and interaction a test should observe. Decide which failures belong in an error boundary and which need explicit handling near an event or request. Compare those boundaries with the adjacent example, then describe tests for its visible retry and error messages.

Further reading: [React roadmap reference](https://algomaster.io/roadmaps/react). The explanations and exercises here are original study notes.
