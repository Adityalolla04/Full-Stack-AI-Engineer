import type { ReactNode } from "react";

type StudySession = {
  id: string;
  topic: string;
  minutes: number;
};

const savedSessions: StudySession[] = [
  { id: "s-1", topic: "React", minutes: 25 },
  { id: "s-2", topic: "TypeScript", minutes: 40 },
  { id: "s-3", topic: "React", minutes: 15 },
];

function appendSession(
  sessions: readonly StudySession[],
  session: StudySession,
): StudySession[] {
  return [...sessions, session];
}

function minutesForTopic(
  sessions: readonly StudySession[],
  topic: string,
): number {
  return sessions
    .filter((session) => session.topic === topic)
    .reduce((total, session) => total + session.minutes, 0);
}

function Summary({ children }: { children: ReactNode }) {
  return <p>{children}</p>;
}

export function JavaScriptFoundationsExample() {
  const currentSessions = appendSession(savedSessions, {
    id: "s-4",
    topic: "React",
    minutes: 20,
  });
  const reactMinutes = minutesForTopic(currentSessions, "React");

  return (
    <Summary>
      {currentSessions.length} sessions · {reactMinutes} minutes studying React
    </Summary>
  );
}
