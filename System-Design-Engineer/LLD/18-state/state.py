"""Enforce valid transitions for an ingestion job."""


class Job:
    TRANSITIONS = {
        "queued": {"running", "cancelled"},
        "running": {"succeeded", "failed", "cancelled"},
        "failed": {"queued"},
        "succeeded": set(),
        "cancelled": set(),
    }

    def __init__(self, job_id):
        self.job_id = job_id
        self.state = "queued"

    def transition(self, new_state):
        if new_state not in self.TRANSITIONS[self.state]:
            raise ValueError(f"cannot move from {self.state} to {new_state}")
        self.state = new_state


def main():
    job = Job("ingest-3")
    for state in ("running", "succeeded"):
        job.transition(state)
        print(job.job_id, "->", job.state)
    try:
        job.transition("running")
    except ValueError as error:
        print(error)


if __name__ == "__main__":
    main()
