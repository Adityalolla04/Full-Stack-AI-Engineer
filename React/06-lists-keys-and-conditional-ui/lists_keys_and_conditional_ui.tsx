import { useState } from "react";

type Task = {
  id: string;
  title: string;
  complete: boolean;
};

const startingTasks: Task[] = [
  { id: "task-read", title: "Read about props", complete: true },
  { id: "task-build", title: "Build a topic card", complete: false },
];

export function TaskList() {
  const [tasks, setTasks] = useState(startingTasks);
  const [showOpenOnly, setShowOpenOnly] = useState(false);
  const visibleTasks = showOpenOnly
    ? tasks.filter((task) => !task.complete)
    : tasks;

  function toggleTask(taskId: string) {
    setTasks((currentTasks) =>
      currentTasks.map((task) =>
        task.id === taskId ? { ...task, complete: !task.complete } : task,
      ),
    );
  }

  return (
    <section>
      <h2>Learning tasks</h2>
      <label>
        <input
          type="checkbox"
          checked={showOpenOnly}
          onChange={(event) => setShowOpenOnly(event.target.checked)}
        />
        Show open tasks only
      </label>
      {visibleTasks.length === 0 ? (
        <p>No tasks match this view.</p>
      ) : (
        <ul>
          {visibleTasks.map((task) => (
            <li key={task.id}>
              <label>
                <input
                  type="checkbox"
                  checked={task.complete}
                  onChange={() => toggleTask(task.id)}
                />
                {task.title}
              </label>
            </li>
          ))}
        </ul>
      )}
    </section>
  );
}
