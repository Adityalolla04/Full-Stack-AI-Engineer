import { useState } from "react";
import type { FormEvent } from "react";

type SessionDraft = {
  topic: string;
  minutes: number;
};

type SessionFormProps = {
  onSave: (session: SessionDraft) => Promise<void>;
};

export function SessionForm({ onSave }: SessionFormProps) {
  const [topic, setTopic] = useState("");
  const [minutes, setMinutes] = useState("");
  const [errors, setErrors] = useState<{
    topic?: string;
    minutes?: string;
    request?: string;
  }>({});
  const [saving, setSaving] = useState(false);
  const [saved, setSaved] = useState(false);

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const parsedMinutes = Number(minutes);
    const nextErrors: typeof errors = {};

    if (!topic.trim()) {
      nextErrors.topic = "Enter a topic.";
    }
    if (!Number.isFinite(parsedMinutes) || parsedMinutes < 1) {
      nextErrors.minutes = "Enter a duration of at least one minute.";
    }
    if (Object.keys(nextErrors).length > 0) {
      setErrors(nextErrors);
      return;
    }

    setErrors({});
    setSaved(false);
    setSaving(true);
    try {
      await onSave({ topic: topic.trim(), minutes: parsedMinutes });
      setSaved(true);
    } catch {
      setErrors({ request: "The session could not be saved. Try again." });
    } finally {
      setSaving(false);
    }
  }

  return (
    <form onSubmit={handleSubmit} aria-busy={saving}>
      <p>
        <label htmlFor="new-session-topic">Topic</label>
        <input
          id="new-session-topic"
          value={topic}
          onChange={(event) => setTopic(event.target.value)}
          aria-invalid={Boolean(errors.topic)}
          aria-describedby={errors.topic ? "topic-error" : undefined}
        />
        {errors.topic && <span id="topic-error">{errors.topic}</span>}
      </p>
      <p>
        <label htmlFor="new-session-minutes">Duration in minutes</label>
        <input
          id="new-session-minutes"
          type="number"
          min="1"
          value={minutes}
          onChange={(event) => setMinutes(event.target.value)}
          aria-invalid={Boolean(errors.minutes)}
          aria-describedby={errors.minutes ? "minutes-error" : undefined}
        />
        {errors.minutes && <span id="minutes-error">{errors.minutes}</span>}
      </p>
      {errors.request && <p role="alert">{errors.request}</p>}
      {saved && <p role="status">Session saved.</p>}
      <button type="submit" disabled={saving}>
        {saving ? "Saving…" : "Save session"}
      </button>
    </form>
  );
}
