"""Notify and unsubscribe listeners when a task changes state."""


class Task:
    def __init__(self, task_id):
        self.task_id = task_id
        self.status = "queued"
        self._listeners = {}
        self._next_listener_id = 0

    def subscribe(self, listener):
        token = self._next_listener_id
        self._next_listener_id += 1
        self._listeners[token] = listener
        return token

    def unsubscribe(self, token):
        self._listeners.pop(token, None)

    def complete(self):
        self.status = "succeeded"
        event = {"task_id": self.task_id, "status": self.status}
        for listener in tuple(self._listeners.values()):
            listener(event)


def main():
    task = Task("task-4")
    events = []
    view_token = task.subscribe(lambda event: events.append(f"view:{event['status']}"))
    task.subscribe(lambda event: events.append(f"audit:{event['task_id']}"))
    task.complete()
    task.unsubscribe(view_token)
    task.complete()
    print("Notifications:", events)


if __name__ == "__main__":
    main()
