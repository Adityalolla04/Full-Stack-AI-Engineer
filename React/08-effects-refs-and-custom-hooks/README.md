# Effects, Refs, and Custom Hooks

[Back to React](../README.md) · [Example](effects_refs_and_custom_hooks.tsx)

## Synchronizing beyond rendering

An effect lets a component synchronize with something outside React after a render has been committed, such as a browser event listener, timer, or network subscription. Its dependencies describe the reactive values that synchronization uses. When those values change, React runs the previous cleanup before setting up the new synchronization; cleanup also runs when the component is removed. This setup-and-cleanup model is why an effect should describe how to connect to an external system, not just serve as a place for any code that runs after rendering.

Refs hold a mutable value across renders without causing another render when the value changes. They are useful for DOM access, such as focusing a field, or for retaining a timer identifier. A custom hook packages reusable stateful logic behind a function that follows the Hooks rules. Calling the same custom hook in two components does not make them share one state instance; it gives each call its own hook state.

## Avoiding synchronization traps

If a value can be calculated from props and state during rendering, an effect usually adds an unnecessary intermediate render. If an action is caused by a particular user event, handle it in that event flow rather than trying to infer it later through an effect. Dependencies should reflect the reactive values used; omitting one can leave a stale closure. For asynchronous work, consider cancellation or ignoring a response that no longer belongs to the current request. Development Strict Mode may repeat setup and cleanup to reveal effects that are not safe to restart.

A common mistake is treating an effect's dependency list as a scheduling preference rather than a description of its inputs. Another is forgetting cleanup, which can leave subscriptions or timers active after the UI changes.

## A changing search query

In a topic search, typing changes the query and triggers synchronization with a search service. If the user types again before the earlier request finishes, the earlier result should not replace the newer one. A ref can also point to the search field so the interface can focus it when the user opens the search panel.

## Practice

Choose an external system for a small feature and describe when it is connected, which changing values require resynchronization, and what cleanup must undo. Trace two requests finishing out of order and decide how to prevent stale results from winning. Identify a behavior that belongs in an event handler rather than an effect, then decide whether a custom hook would make the logic clearer. Trace the setup, cleanup, and ref use in the adjacent example, then adapt the hook to another browser subscription.

Further reading: [React roadmap reference](https://algomaster.io/roadmaps/react). The explanations and exercises here are original study notes.
