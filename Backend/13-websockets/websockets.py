"""Model WebSocket-style room broadcasts without opening network connections."""


class DemoRoomHub:
    def __init__(self):
        self.rooms = {}

    def connect(self, room, client):
        self.rooms.setdefault(room, set()).add(client)

    def disconnect(self, room, client):
        self.rooms.get(room, set()).discard(client)

    def broadcast(self, room, event):
        return {client: dict(event) for client in sorted(self.rooms.get(room, set()))}


def main():
    hub = DemoRoomHub()
    hub.connect("group-session-1", "learner-ava")
    hub.connect("group-session-1", "learner-lee")
    hub.connect("group-session-2", "learner-kai")
    event = {"type": "timer_updated", "seconds_remaining": 300}
    print("Group 1 recipients:", hub.broadcast("group-session-1", event))
    hub.disconnect("group-session-1", "learner-lee")
    print("After disconnect:", hub.broadcast("group-session-1", event))
    print("DEMO ONLY: no handshake, authentication, heartbeat, or cross-server routing is implemented.")


if __name__ == "__main__":
    main()
