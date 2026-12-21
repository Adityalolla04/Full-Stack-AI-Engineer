import { useEffect, useState } from "react";

type DocumentData = {
  id: string;
  title: string;
  summary: string;
};

type DocumentState =
  | { status: "loading"; id: string }
  | { status: "success"; id: string; document: DocumentData }
  | { status: "error"; id: string; message: string };

function isDocumentData(value: unknown): value is DocumentData {
  if (typeof value !== "object" || value === null) {
    return false;
  }
  return (
    "id" in value &&
    typeof value.id === "string" &&
    "title" in value &&
    typeof value.title === "string" &&
    "summary" in value &&
    typeof value.summary === "string"
  );
}

export function DocumentPage({ documentId }: { documentId: string }) {
  const [state, setState] = useState<DocumentState>({
    status: "loading",
    id: documentId,
  });

  useEffect(() => {
    const controller = new AbortController();
    setState({ status: "loading", id: documentId });

    async function loadDocument() {
      try {
        const response = await fetch(
          `/api/documents/${encodeURIComponent(documentId)}`,
          { signal: controller.signal },
        );
        if (!response.ok) {
          throw new Error("The document could not be loaded.");
        }

        const payload: unknown = await response.json();
        if (!isDocumentData(payload)) {
          throw new Error("The server returned an unexpected document.");
        }
        setState({ status: "success", id: documentId, document: payload });
      } catch (error) {
        if (controller.signal.aborted) {
          return;
        }
        setState({
          status: "error",
          id: documentId,
          message:
            error instanceof Error ? error.message : "An unexpected error occurred.",
        });
      }
    }

    void loadDocument();
    return () => controller.abort();
  }, [documentId]);

  const currentState =
    state.id === documentId
      ? state
      : { status: "loading" as const, id: documentId };

  if (currentState.status === "loading") {
    return <p role="status">Loading document…</p>;
  }
  if (currentState.status === "error") {
    return <p role="alert">{currentState.message}</p>;
  }

  return (
    <article>
      <h1>{currentState.document.title}</h1>
      <p>{currentState.document.summary}</p>
    </article>
  );
}
