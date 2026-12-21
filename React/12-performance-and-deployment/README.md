# Performance and Deployment

[Back to React](../README.md) · [Example](performance_and_deployment.tsx)

## Optimize from evidence

Performance is about how quickly and smoothly a person can use the interface, not how many optimization techniques appear in the code. Start by observing a realistic scenario with browser performance tools or React's profiler. A slow initial load may come from a large JavaScript bundle or network request; an interaction that stalls may come from expensive rendering or work on the main thread. Measuring helps identify which problem is real.

Code splitting can defer an infrequently used screen until it is needed, reducing initial work. It also creates a later loading boundary and can introduce an extra wait when that screen opens. Memoization can avoid repeated calculations or renders when inputs are stable, but adds comparison and maintenance costs and cannot compensate for incorrect state design. Very large lists may benefit from pagination or virtualization, though virtualization changes how content appears to assistive technology and needs careful testing.

## From development to production

A production build can differ from a local development server in routing, asset paths, environment settings, and caching. Client-side routes need server fallback behavior so a direct reload can reach the right screen. Values compiled into frontend JavaScript are visible to users; private credentials belong on a server, not in client configuration. Test the built application with realistic network conditions and verify that users can load important routes and recover from failed resources.

A common mistake is memoizing everything without measuring, which can make code harder to change without improving the experience. Another is assuming that a route working through in-app navigation will also work after a direct URL load, or placing a secret in a browser-exposed environment variable.

## A large report screen

Imagine a dashboard whose summary is needed immediately but whose detailed analytics are used only occasionally. Measuring the initial load may justify loading the report screen separately. After opening it, profiling can reveal whether rendering its large result list is the actual bottleneck. The optimization should be evaluated against the same user action, not assumed effective because the bundle or component changed.

## Practice

Choose a representative dashboard interaction and decide what timing or rendering information would reveal its bottleneck. Compare the initial load with opening a less-used report, and consider the cost of a new loading boundary. Plan how a direct reload of a nested route will work after deployment and identify which configuration values are safe to expose. Use the adjacent profiler example to examine what a render measurement tells you, then outline how you would verify the same feature after deployment.

Further reading: [React roadmap reference](https://algomaster.io/roadmaps/react). The explanations and exercises here are original study notes.
