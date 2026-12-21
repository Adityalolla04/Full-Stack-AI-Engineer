"""Model learner, session, and topic relationships shown in a class diagram."""

from dataclasses import dataclass, field


@dataclass
class Topic:
    topic_id: str
    title: str


@dataclass
class StudySession:
    session_id: str
    topic: Topic
    minutes: int


@dataclass
class Learner:
    learner_id: str
    sessions: list = field(default_factory=list)

    def add_session(self, session):
        self.sessions.append(session)


def main():
    learner = Learner("learner-1")
    topic = Topic("topic-8", "Consistency models")
    learner.add_session(StudySession("session-4", topic, 25))
    print("Learner 1 ---- 0..* StudySession")
    print("StudySession * ---- 1 Topic")
    print(f"{learner.learner_id} has {len(learner.sessions)} session")


if __name__ == "__main__":
    main()
