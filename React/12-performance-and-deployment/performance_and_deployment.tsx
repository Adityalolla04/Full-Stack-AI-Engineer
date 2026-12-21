import { Profiler } from "react";

type StudySession = {
  id: string;
  topic: string;
  minutes: number;
};

function reportRender(
  id: string,
  phase: "mount" | "update" | "nested-update",
  actualDuration: number,
) {
  console.info(`${id} ${phase}: ${actualDuration.toFixed(1)} ms`);
}

function SessionSummary({ sessions }: { sessions: StudySession[] }) {
  const totalMinutes = sessions.reduce(
    (total, session) => total + session.minutes,
    0,
  );

  return (
    <section>
      <h2>Study summary</h2>
      <p>{sessions.length} sessions · {totalMinutes} minutes</p>
    </section>
  );
}

export function MeasuredSessionSummary({
  sessions,
}: {
  sessions: StudySession[];
}) {
  return (
    <Profiler id="session-summary" onRender={reportRender}>
      <SessionSummary sessions={sessions} />
    </Profiler>
  );
}
