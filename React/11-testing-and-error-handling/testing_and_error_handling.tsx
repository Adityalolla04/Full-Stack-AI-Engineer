import { Component } from "react";
import type { ErrorInfo, ReactNode } from "react";
import { useState } from "react";

type BoundaryState = {
  hasError: boolean;
  retryKey: number;
};

export class SessionPanelBoundary extends Component<
  { children: ReactNode },
  BoundaryState
> {
  state: BoundaryState = { hasError: false, retryKey: 0 };

  static getDerivedStateFromError(): Partial<BoundaryState> {
    return { hasError: true };
  }

  componentDidCatch(error: Error, _info: ErrorInfo) {
    console.error("Study session panel failed to render.", error);
  }

  render() {
    if (this.state.hasError) {
      return (
        <section role="alert">
          <p>The session panel is unavailable.</p>
          <button
            type="button"
            onClick={() =>
              this.setState((state) => ({
                hasError: false,
                retryKey: state.retryKey + 1,
              }))
            }
          >
            Try again
          </button>
        </section>
      );
    }

    return <div key={this.state.retryKey}>{this.props.children}</div>;
  }
}

export function SaveSessionButton({
  save,
}: {
  save: () => Promise<void>;
}) {
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState("");

  async function handleSave() {
    setSaving(true);
    setError("");
    try {
      await save();
    } catch {
      setError("The session could not be saved. Try again.");
    } finally {
      setSaving(false);
    }
  }

  return (
    <div>
      {error && <p role="alert">{error}</p>}
      <button type="button" onClick={handleSave} disabled={saving}>
        {saving ? "Saving…" : "Save session"}
      </button>
    </div>
  );
}
