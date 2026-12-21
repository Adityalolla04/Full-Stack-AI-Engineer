# Shared State and Reducers

[Back to React](../README.md) · [Example](shared_state_and_reducers.tsx)

## Giving information a clear owner

State is easiest to maintain when one component owns the value and the UI that changes it. When siblings need to coordinate, lift that state to their nearest common parent and pass the value and relevant actions down. This makes the relationship explicit, though it can add responsibility to a parent or require passing props through intermediate components.

Context can make a value available across a deeper component tree without threading it through every layer. It is useful for broadly needed values such as a theme or current account, but it does not automatically make state management simpler or prevent consumers from re-rendering when a provided value changes. A reducer centralizes transitions: an action describes what happened, and the reducer determines the next state. This can make a feature with many related transitions easier to reason about, while adding ceremony to a small interaction.

It also helps to distinguish client UI state from server data. A form draft, open dialog, or selected tab is usually local UI state. Fetched documents have freshness, caching, and synchronization concerns that may be better handled as server state rather than copied into several unrelated component states. Derived values such as counts and filtered results should generally come from their source data instead of being stored in parallel.

## A shared filter

In a planner, a selected date filter controls both the session list and its summary. Keeping one filter value ensures those views agree. If a separate component also needs the same value, lifting it or providing it through context may help; if only one control uses it, a local state variable is simpler. A reducer can be useful if changing the date also resets a page selection and updates other related UI decisions.

## Practice

For a planner feature, identify the owner of the filter, account information, form draft, and fetched documents. Describe which values are derived and which need independent state. For a feature with several transitions, list the events and the state each one changes; then weigh the clarity of a reducer against the extra structure it introduces. Trace how the adjacent example shares one filter between the list and summary, then adapt its transitions to your scenario.

Further reading: [React roadmap reference](https://algomaster.io/roadmaps/react). The explanations and exercises here are original study notes.
