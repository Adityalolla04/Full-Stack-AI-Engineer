"""Represent a task-creation request as an idempotent command."""

from dataclasses import dataclass


@dataclass(frozen=True)
class CreateTask:
    command_id: str
    title: str


class TaskHandler:
    def __init__(self):
        self.tasks = {}
        self.results = {}

    def execute(self, command):
        if command.command_id in self.results:
            return self.results[command.command_id]
        task_id = f"task-{len(self.tasks) + 1}"
        self.tasks[task_id] = {"title": command.title, "status": "queued"}
        self.results[command.command_id] = task_id
        return task_id


def main():
    handler = TaskHandler()
    command = CreateTask("request-51", "Review consistency notes")
    print("First execution:", handler.execute(command))
    print("Retry:", handler.execute(command))
    print("Stored tasks:", handler.tasks)


if __name__ == "__main__":
    main()
