import { useState } from "react";

export function SessionCounter() {
  const [sessions, setSessions] = useState(0);
  const minutesStudied = sessions * 25;

  function addTwoSessions() {
    setSessions((currentSessions) => currentSessions + 1);
    setSessions((currentSessions) => currentSessions + 1);
  }

  return (
    <section aria-labelledby="counter-heading">
      <h2 id="counter-heading">Study sessions</h2>
      <p>
        {sessions} sessions · {minutesStudied} minutes
      </p>
      <button type="button" onClick={addTwoSessions}>
        Add two sessions
      </button>
      <button type="button" onClick={() => setSessions(0)}>
        Reset
      </button>
    </section>
  );
}
