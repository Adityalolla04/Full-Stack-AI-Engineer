import * as React from "react";

type StudySession = {
  id: string;
  topic: string;
  minutes: number;
};

type SessionsState =
  | { status: "loading" }
  | { status: "success"; sessions: StudySession[] }
  | { status: "error"; message: string };

export function TypedSessionsPanel({
  state,
}: {
  state: SessionsState;
}): React.ReactNode {
  if (state.status === "loading") {
    return <p role="status">Loading study sessions…</p>;
  }

  if (state.status === "error") {
    return <p role="alert">{state.message}</p>;
  }

  if (state.sessions.length === 0) {
    return <p>No sessions have been recorded.</p>;
  }

  return (
    <ul aria-label="Study sessions">
      {state.sessions.map((session) => (
        <li key={session.id}>
          {session.topic}: {session.minutes} minutes
        </li>
      ))}
    </ul>
  );
}
