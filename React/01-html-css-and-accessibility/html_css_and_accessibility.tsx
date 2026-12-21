import { useState } from "react";
import type { FormEvent } from "react";

export function AccessibleSessionForm() {
  const [confirmation, setConfirmation] = useState("");

  function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const formData = new FormData(event.currentTarget);
    const topic = String(formData.get("topic") ?? "").trim();
    const minutes = Number(formData.get("minutes"));

    if (topic && Number.isFinite(minutes) && minutes >= 1) {
      setConfirmation(`A ${minutes}-minute session for ${topic} is ready.`);
    }
  }

  return (
    <main>
      <h1>Start a study session</h1>
      <form onSubmit={handleSubmit}>
        <p>
          <label htmlFor="session-topic">Topic</label>
          <input id="session-topic" name="topic" required />
        </p>
        <p>
          <label htmlFor="session-minutes">Duration in minutes</label>
          <input
            id="session-minutes"
            name="minutes"
            type="number"
            min="1"
            required
          />
        </p>
        <button type="submit">Start session</button>
      </form>
      <p role="status" aria-live="polite">
        {confirmation}
      </p>
    </main>
  );
}
