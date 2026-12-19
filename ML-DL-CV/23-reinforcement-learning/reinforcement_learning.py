"""Train a tabular Q-learning agent to reach a gridworld goal."""

import numpy as np


def move(state, action, grid_size):
    row, column = divmod(state, grid_size)
    if action == 0:
        row = max(0, row - 1)
    elif action == 1:
        row = min(grid_size - 1, row + 1)
    elif action == 2:
        column = max(0, column - 1)
    else:
        column = min(grid_size - 1, column + 1)
    return row * grid_size + column


def main():
    rng = np.random.default_rng(23)
    grid_size = 4
    state_count = grid_size * grid_size
    goal = state_count - 1
    q_values = np.zeros((state_count, 4))
    learning_rate, discount, exploration = 0.2, 0.95, 0.3

    for _ in range(1200):
        state = 0
        for _ in range(40):
            if rng.random() < exploration:
                action = int(rng.integers(4))
            else:
                action = int(np.argmax(q_values[state]))
            next_state = move(state, action, grid_size)
            reward = 1.0 if next_state == goal else -0.02
            target = reward
            if next_state != goal:
                target += discount * np.max(q_values[next_state])
            q_values[state, action] += learning_rate * (
                target - q_values[state, action]
            )
            state = next_state
            if state == goal:
                break

    state = 0
    route = [state]
    for _ in range(20):
        state = move(state, int(np.argmax(q_values[state])), grid_size)
        route.append(state)
        if state == goal:
            break
    print("Greedy route from start to goal:", route)
    print(f"Reached goal: {route[-1] == goal}")


if __name__ == "__main__":
    main()
