# React

This curriculum follows the decisions involved in building a React interface, from the browser fundamentals beneath it to testing and deployment. The topics build on one another, but they are also useful as reference notes when a feature raises a particular question. Each topic README links to a focused TypeScript or TSX example beside it and includes steps for exploring the idea in your own scenario.

## Concept index

1. [HTML, CSS, and accessibility](01-html-css-and-accessibility/README.md) · [Example](01-html-css-and-accessibility/html_css_and_accessibility.tsx) — build a sound, inclusive foundation with semantic markup and responsive styles.
2. [JavaScript foundations](02-javascript-foundations/README.md) · [Example](02-javascript-foundations/javascript_foundations.tsx) — understand the language features that React components rely on.
3. [TypeScript foundations](03-typescript-foundations/README.md) · [Example](03-typescript-foundations/typescript_foundations.tsx) — describe data and component contracts while recognizing where compile-time types end.
4. [Components, JSX, and props](04-components-jsx-and-props/README.md) · [Example](04-components-jsx-and-props/components_jsx_and_props.tsx) — divide an interface into predictable units and pass information between them.
5. [State, events, and rendering](05-state-events-and-rendering/README.md) · [Example](05-state-events-and-rendering/state_events_and_rendering.tsx) — connect user actions to state changes and the UI React renders.
6. [Lists, keys, and conditional UI](06-lists-keys-and-conditional-ui/README.md) · [Example](06-lists-keys-and-conditional-ui/lists_keys_and_conditional_ui.tsx) — render changing collections while preserving item identity and meaningful states.
7. [Forms and validation](07-forms-and-validation/README.md) · [Example](07-forms-and-validation/forms_and_validation.tsx) — collect user input, explain errors, and handle asynchronous submission.
8. [Effects, refs, and custom hooks](08-effects-refs-and-custom-hooks/README.md) · [Example](08-effects-refs-and-custom-hooks/effects_refs_and_custom_hooks.tsx) — synchronize with external systems and organize reusable behavior.
9. [Routing and API integration](09-routing-and-api-integration/README.md) · [Example](09-routing-and-api-integration/routing_and_api_integration.tsx) — connect URLs and screens to data that arrives over a network.
10. [Shared state and reducers](10-shared-state-and-reducers/README.md) · [Example](10-shared-state-and-reducers/shared_state_and_reducers.tsx) — choose clear ownership and update rules when features coordinate.
11. [Testing and error handling](11-testing-and-error-handling/README.md) · [Example](11-testing-and-error-handling/testing_and_error_handling.tsx) — check user-visible behavior and make failures recoverable.
12. [Performance and deployment](12-performance-and-deployment/README.md) · [Example](12-performance-and-deployment/performance_and_deployment.tsx) — measure real costs, make justified optimizations, and prepare an app for production.

## How to use the curriculum

Read a concept alongside a feature you can picture in a real product. Before implementing it, describe what the user is trying to do, what information the interface needs, and what should happen when something goes wrong. Then open the adjacent example, trace how it works, and adapt it to your scenario. Explaining your design choices in your own words helps distinguish a deliberate choice from a pattern copied without context.

The sequence starts with browser behavior and JavaScript because React builds on both. Components and state then provide a vocabulary for describing interfaces; lists and forms apply that vocabulary to common interactions. Effects, routing, and shared state address synchronization and coordination across the application. Testing and performance bring the earlier decisions back into view: a useful interface should remain understandable when it fails, and optimization should respond to evidence rather than guesswork.

The same principles recur throughout the topics: use the platform's built-in semantics, keep each piece of state in a clear place, represent asynchronous outcomes explicitly, and prefer behavior that can be observed and tested. A study planner appears in several examples so you can see how the concerns connect: its accessible form creates a session, state updates its summary, routing makes it shareable, tests cover the interaction, and performance work begins only if measurement points to a problem.
