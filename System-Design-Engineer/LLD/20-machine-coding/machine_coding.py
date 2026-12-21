"""Implement a small task-manager vertical slice with explicit edge cases."""

from dataclasses import dataclass


@dataclass
class Task:
    task_id: str
    title: str
    priority: int
    status: str = "open"


class TaskManager:
    def __init__(self):
        self._tasks = {}

    def create(self, task_id, title, priority):
        if task_id in self._tasks:
            raise ValueError("task ID already exists")
        if not title.strip():
            raise ValueError("title cannot be empty")
        task = Task(task_id, title.strip(), priority)
        self._tasks[task_id] = task
        return task

    def by_priority(self):
        return sorted(self._tasks.values(), key=lambda task: task.priority, reverse=True)

    def complete(self, task_id):
        task = self._tasks[task_id]
        if task.status != "open":
            raise ValueError("only open tasks can be completed")
        task.status = "completed"
        return task


def main():
    manager = TaskManager()
    manager.create("task-a", "Review CAP", priority=2)
    manager.create("task-b", "Estimate storage", priority=5)
    print("Priority order:", [task.task_id for task in manager.by_priority()])
    completed = manager.complete("task-b")
    print("Completed:", completed.status)


if __name__ == "__main__":
    main()
