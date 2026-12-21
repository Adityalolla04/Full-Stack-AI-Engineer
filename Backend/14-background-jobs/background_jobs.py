"""Run a fake background job with one bounded retry and in-memory state."""
from collections import deque
from dataclasses import dataclass


@dataclass
class Job:
    job_id: str
    kind: str
    status: str = "queued"
    attempts: int = 0


class DemoWorker:
    def __init__(self):
        self.pending = deque()
        self.jobs = {}

    def enqueue(self, job):
        self.jobs[job.job_id] = job
        self.pending.append(job.job_id)

    def run(self):
        while self.pending:
            job = self.jobs[self.pending.popleft()]
            job.status = "running"
            job.attempts += 1
            print(f"{job.job_id}: attempt {job.attempts}")
            if job.kind == "monthly-summary" and job.attempts == 1:
                job.status = "retrying"
                self.pending.append(job.job_id)
            else:
                job.status = "completed"


def main():
    worker = DemoWorker()
    worker.enqueue(Job("job-demo-1", "monthly-summary"))
    worker.run()
    job = worker.jobs["job-demo-1"]
    print("Final state:", {"status": job.status, "attempts": job.attempts})
    print("This model has no durable queue, clock, worker process, or external effects.")


if __name__ == "__main__":
    main()
