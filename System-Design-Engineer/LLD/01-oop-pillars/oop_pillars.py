"""Use encapsulation and polymorphism to deliver notifications."""

from abc import ABC, abstractmethod


class Sender(ABC):
    @abstractmethod
    def send(self, recipient, message):
        raise NotImplementedError


class EmailSender(Sender):
    def send(self, recipient, message):
        return f"email to {recipient}: {message}"


class TextSender(Sender):
    def send(self, recipient, message):
        return f"text to {recipient}: {message}"


class Notification:
    def __init__(self, sender):
        self._sender = sender

    def deliver(self, recipient, message):
        if not recipient or not message:
            raise ValueError("recipient and message are required")
        return self._sender.send(recipient, message)


def main():
    for sender in (EmailSender(), TextSender()):
        print(Notification(sender).deliver("learner-3", "Session saved"))


if __name__ == "__main__":
    main()
