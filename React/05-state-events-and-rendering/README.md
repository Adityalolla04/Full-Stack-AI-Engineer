# State, Events, and Rendering

[Back to React](../README.md) · [Example](state_events_and_rendering.tsx)

## From an interaction to a new screen

State is information React retains between renders for a component. When a user interaction calls a state setter, React schedules another render using the updated value. The render describes what the UI should look like now; React then updates the browser DOM as needed. This model connects user actions to visible outcomes without requiring manual DOM updates for ordinary interface changes.

Each render has its own state snapshot. Calling a setter does not change the local value in the currently running event handler, and React may batch updates together. When a new value depends on the previous one, an updater function expresses that relationship so multiple queued changes build on the latest state. For objects and arrays, create updated values rather than mutating the existing state. Values that can be calculated from current props or state usually do not need a second state variable.

## Keeping updates understandable

State should live in the component that owns the interaction, or be lifted to a common parent when multiple parts need to coordinate. Keeping it local reduces unnecessary coupling; lifting it makes the shared relationship explicit but can enlarge a parent component's responsibilities. Avoid storing derived totals, filtered lists, or formatted labels independently when they can be computed from the source values.

A common mistake is expecting a setter to synchronously change the current render's value. Mutating a state object is another: React may not see a new reference to render, and other code may observe an unexpected in-place change. Effects are also not a substitute for straightforward derived calculations.

## A session timer

In a study timer, starting, pausing, and resetting are user events that change the timer's state. The display is then derived from that state. If starting a session increments a count, deriving the next count from the prior state ensures that closely spaced updates do not overwrite one another.

## Practice

Describe the state a timer needs and the events that change it. Trace two quick increments and explain why each must use the latest prior value. Decide which display values can be derived instead of stored, then consider what should happen if the user resets while a session is active. Use the adjacent example to trace the queued updates, then adapt the interaction to a timer or another stateful feature.

Further reading: [React roadmap reference](https://algomaster.io/roadmaps/react). The explanations and exercises here are original study notes.
