"""Clone a study-plan prototype with independent mutable tasks."""

from copy import deepcopy
from dataclasses import dataclass, field


@dataclass
class StudyPlan:
    plan_id: str
    tasks: list = field(default_factory=list)
    labels: tuple = ()

    def clone_for(self, new_plan_id):
        clone = deepcopy(self)
        clone.plan_id = new_plan_id
        return clone


def main():
    template = StudyPlan("template", ["Read CAP", "Review notes"], ("HLD",))
    learner_plan = template.clone_for("plan-22")
    learner_plan.tasks.append("Practice partition behavior")
    print("Template tasks:", template.tasks)
    print("Learner tasks:", learner_plan.tasks)
    print("Immutable labels shared by value:", template.labels == learner_plan.labels)


if __name__ == "__main__":
    main()
