# Lists, Keys, and Conditional UI

[Back to React](../README.md) · [Example](lists_keys_and_conditional_ui.tsx)

## Rendering changing collections

An application often turns an array of data into a collection of repeated UI: sessions in a history, topics in a menu, or tasks in a planner. Each rendered item needs a key that identifies it among its siblings. React uses keys to match items across renders, preserving the right component and its local state when the collection changes. A stable identifier from the data is usually the best choice.

Conditional rendering determines which part of the interface fits the current situation. A request may be loading, complete with results, complete with no results, or failed. Making those states explicit helps the user understand what happened and what action is available. Filtering can also produce an empty result even when the underlying collection is not empty, so it may deserve a different message from a genuinely empty account.

## Identity and edge cases

An array index can identify an item only when its position will never change. If an item is inserted, removed, or reordered, index keys can cause input values or other local state to appear on the wrong row. Random keys are no better: changing the key tells React the item is entirely new. Keys need to be unique among siblings, not across the whole application.

For a small list, rendering every item is simple and often best. Very large collections may need pagination or virtualization, but these add complexity and should fit the interaction and accessibility needs of the list. A common mistake is rendering only the successful-data case and leaving loading, empty, or error situations ambiguous.

## A reorderable topic list

Imagine a learner rearranging topics while entering a note beside each one. The key must follow the topic's identity, not its current position, so moving a row does not transfer its note field to a different topic. If a filter hides all topics, the interface should explain that no items match rather than imply that no topics exist.

## Practice

Plan a list that supports adding, removing, and reordering entries. Choose the identity each entry will use and describe what a user would observe if that identity changed. Define separate messages for loading, a truly empty collection, no filter matches, and a failed request. Compare the stable keys and empty-filter state in the adjacent example, then extend the list to support reordering.

Further reading: [React roadmap reference](https://algomaster.io/roadmaps/react). The explanations and exercises here are original study notes.
