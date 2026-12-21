# Components, JSX, and Props

[Back to React](../README.md) · [Example](components_jsx_and_props.tsx)

## Describing an interface in pieces

A React component describes part of the UI from its inputs and current state. JSX is JavaScript syntax for expressing the element structure that React renders; it lets markup-like structure sit close to the values that determine it. A component can compose smaller components, so an application becomes a tree of understandable responsibilities rather than one long rendering function.

Props carry information from a parent to a child. They make a component's dependencies visible: a topic card might receive a topic name, the minutes studied, and an action the user can take. A child should treat its props as read-only and ask its parent to perform changes through an event callback. Keeping rendering free of side effects makes the same inputs produce a predictable description of the interface; network requests and subscriptions belong elsewhere.

## Choosing component boundaries

Split a component when a section has its own purpose, meaningful inputs, or behavior that deserves a name. Reusing a component can keep visual and behavioral rules consistent, but extracting every small element can make navigation through the tree harder than reading the original. A component with many unrelated props may be carrying too many responsibilities. Prop drilling through several layers can signal that information belongs higher in the tree or may be a candidate for shared context, but context is not automatically needed.

A frequent mistake is mutating props or triggering a request during rendering. Another is creating abstractions before there is a second use case, leaving a generic component that is harder to understand than the feature it was meant to simplify.

## A study dashboard

Consider a dashboard with a daily summary, a topic list, and a card for each topic. The summary can receive its total from the parent, while each card receives only the data and action it needs. This division makes it clearer which component owns the data and which one presents it.

## Practice

Sketch the dashboard as a component tree and write down the information each part needs. Decide which values should be props and which user actions should travel back to a parent as callbacks. Identify any component that mixes unrelated jobs, then compare the clarity of a small extraction with the extra indirection it creates. Compare your boundaries with the adjacent example and reshape its card for a different product feature.

Further reading: [React roadmap reference](https://algomaster.io/roadmaps/react). The explanations and exercises here are original study notes.
