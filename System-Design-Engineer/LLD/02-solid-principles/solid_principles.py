"""Separate enrollment policy from receipt delivery behind a small contract."""


class EnrollmentRepository:
    def __init__(self):
        self.enrollments = set()

    def add(self, learner, course):
        key = (learner, course)
        if key in self.enrollments:
            return False
        self.enrollments.add(key)
        return True


class ConsoleReceiptSender:
    def send(self, learner, course):
        print(f"Receipt sent to {learner} for {course}")


class EnrollmentService:
    def __init__(self, repository, receipt_sender):
        self.repository = repository
        self.receipt_sender = receipt_sender

    def enroll(self, learner, course):
        if not self.repository.add(learner, course):
            return "already enrolled"
        self.receipt_sender.send(learner, course)
        return "enrolled"


def main():
    service = EnrollmentService(EnrollmentRepository(), ConsoleReceiptSender())
    print(service.enroll("learner-2", "course-7"))
    print(service.enroll("learner-2", "course-7"))


if __name__ == "__main__":
    main()
