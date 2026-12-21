# JavaScript Foundations

[Back to React](../README.md) · [Example](javascript_foundations.tsx)

## The language underneath React

React uses JavaScript expressions, functions, arrays, objects, modules, and asynchronous operations. Understanding those features makes component behavior easier to reason about because many surprising UI bugs are ordinary JavaScript behavior appearing inside a render or event handler.

Arrays and objects are values held by reference. If code changes an object in place, another part of the application holding that same reference may observe the change without React receiving a new value. Creating a new array or object for an update makes the change explicit and easier to trace. Functions can also close over variables from the scope where they were created. Closures are useful for callbacks, but a callback may retain an earlier value when its surrounding context changes.

Promises represent work that completes later. Async functions make promise-based flows easier to read, but a request can still succeed, fail, or finish after the user has moved on. Modules help separate related responsibilities and keep names from leaking across a project.

## Applying it thoughtfully

Immutable updates make changes predictable, but copying nested data can become verbose; shape data so common updates are manageable instead of adding abstraction everywhere. Array transformations such as filtering, mapping, and reducing can make data flow clear, but a long chain of transformations may obscure intent. Choose names and intermediate concepts that make the operation readable. Handle rejected requests and empty results explicitly rather than treating an asynchronous operation as if it always returns immediately.

A frequent mistake is to confuse an object reference with a deep copy or to assume an async function pauses the whole application. Another is to duplicate a value that could be derived from existing data, creating two sources that can disagree.

## A planner example

Suppose a study planner loads saved sessions and displays the total minutes for a selected topic. JavaScript transforms the returned collection, calculates the total, and formats the result. The request itself may take time or fail, so the interface must not assume that the data is already available.

## Practice

Describe a session record and the transformations needed to filter it by topic and calculate a total. Work through how a new session changes the collection without modifying the original reference. Outline the request's success and failure outcomes, and consider what a callback would retain if it were created before the selected topic changed. Compare the array transformations in the adjacent example, then adapt them to a different topic and data set.

Further reading: [React roadmap reference](https://algomaster.io/roadmaps/react). The explanations and exercises here are original study notes.
