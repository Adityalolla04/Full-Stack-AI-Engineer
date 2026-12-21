import { useReducer } from "react";

type StudySession = {
  id: string;
  topic: string;
  minutes: number;
};

type FilterState = {
  topic: string;
};

type FilterAction = {
  type: "topic-selected";
  topic: string;
};

const sessions: StudySession[] = [
  { id: "s-1", topic: "React", minutes: 25 },
  { id: "s-2", topic: "TypeScript", minutes: 40 },
  { id: "s-3", topic: "React", minutes: 15 },
];

function filterReducer(state: FilterState, action: FilterAction): FilterState {
  switch (action.type) {
    case "topic-selected":
      return { ...state, topic: action.topic };
  }
  return state;
}

export function SharedSessionFilter() {
  const [filter, dispatch] = useReducer(filterReducer, { topic: "all" });
  const visibleSessions =
    filter.topic === "all"
      ? sessions
      : sessions.filter((session) => session.topic === filter.topic);
  const totalMinutes = visibleSessions.reduce(
    (total, session) => total + session.minutes,
    0,
  );

  return (
    <section>
      <label htmlFor="session-filter">Topic</label>
      <select
        id="session-filter"
        value={filter.topic}
        onChange={(event) =>
          dispatch({ type: "topic-selected", topic: event.target.value })
        }
      >
        <option value="all">All topics</option>
        <option value="React">React</option>
        <option value="TypeScript">TypeScript</option>
      </select>
      <p>{visibleSessions.length} sessions · {totalMinutes} minutes</p>
      <ul>
        {visibleSessions.map((session) => (
          <li key={session.id}>
            {session.topic}: {session.minutes} minutes
          </li>
        ))}
      </ul>
    </section>
  );
}
