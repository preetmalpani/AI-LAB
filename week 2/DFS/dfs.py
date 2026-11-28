from typing import List, Optional, Set, Tuple

State = Tuple[int, ...]

GOAL_STATE: State = (1, 2, 3, 4, 5, 6, 7, 8, 0)

# Moves as (row_delta, col_delta, move_name) for the blank (0)
MOVES: List[Tuple[int, int, str]] = [
    (-1, 0, "Up"),
    (1, 0, "Down"),
    (0, -1, "Left"),
    (0, 1, "Right"),
]


def print_board(state: State) -> None:
    for i in range(0, 9, 3):
        print(" ".join(str(x) for x in state[i : i + 3]))
    print()


def get_neighbors(state: State) -> List[Tuple[State, str]]:
    neighbors: List[Tuple[State, str]] = []
    zero_idx = state.index(0)
    row, col = divmod(zero_idx, 3)

    for dr, dc, move_name in MOVES:
        new_r, new_c = row + dr, col + dc
        if 0 <= new_r < 3 and 0 <= new_c < 3:
            new_idx = new_r * 3 + new_c
            board_list = list(state)
            board_list[zero_idx], board_list[new_idx] = (
                board_list[new_idx],
                board_list[zero_idx],
            )
            neighbors.append((tuple(board_list), move_name))

    return neighbors


def dfs_8_puzzle(
    start: State, goal: State = GOAL_STATE, max_depth: int = 25
) -> Optional[List[Tuple[State, str]]]:
    visited: Set[State] = set()

    def dfs(
        current: State,
        depth: int,
        path: List[Tuple[State, str]],
    ) -> Optional[List[Tuple[State, str]]]:
        if current == goal:
            return path

        if depth >= max_depth:
            return None

        visited.add(current)

        for next_state, move_name in get_neighbors(current):
            if next_state not in visited:
                result = dfs(next_state, depth + 1, path + [(next_state, move_name)])
                if result is not None:
                    return result

        return None

    return dfs(start, 0, [(start, "Start")])


def read_input() -> State:
    print("1WA24CS217")
    print("Enter the 3x3 puzzle (use 0 for the blank):")
    values: List[int] = []
    while len(values) < 9:
        parts = input().strip().split()
        values.extend(int(x) for x in parts)
    return tuple(values[:9])


if __name__ == "__main__":
    # Example input:
    # 1 2 3
    # 0 4 6
    # 7 5 8
    start_state = read_input()

    solution = dfs_8_puzzle(start_state, GOAL_STATE, max_depth=25)

    if solution is None:
        print("No solution found within the depth limit.")
    else:
        print(f"\nSolved in {len(solution) - 1} steps:\n")
        for step_num, (board, action) in enumerate(solution):
            print(f"Step {step_num} ({action}):")
            print_board(board)
