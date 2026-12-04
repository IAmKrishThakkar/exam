"""Practical 1c: N-Queens CSP solved with Backtracking and Forward Checking."""


def is_safe(board, row, col):
    for c in range(col):
        if board[row][c] == "Q":
            return False
    for r, c in zip(range(row, -1, -1), range(col, -1, -1)):
        if board[r][c] == "Q":
            return False
    for r, c in zip(range(row, len(board)), range(col, -1, -1)):
        if board[r][c] == "Q":
            return False
    return True


def solve_n_queens_backtracking(n):
    board = [["." for _ in range(n)] for _ in range(n)]
    solutions = []
    steps = []

    def backtrack(col):
        if col == n:
            solutions.append(["".join(row) for row in board])
            steps.append(f"Solution #{len(solutions)} found at col {col}")
            return

        for row in range(n):
            if is_safe(board, row, col):
                board[row][col] = "Q"
                steps.append(f"Place Q at ({row}, {col})")
                backtrack(col + 1)
                board[row][col] = "."
                steps.append(f"Backtrack from ({row}, {col})")

    backtrack(0)
    return solutions, steps


def solve_n_queens_forward_checking(n):
    board = [["." for _ in range(n)] for _ in range(n)]
    solutions = []
    steps = []
    domains = [set(range(n)) for _ in range(n)]

    def backtrack(col, current_domains):
        if col == n:
            solutions.append(["".join(row) for row in board])
            steps.append(f"Solution #{len(solutions)} found")
            return

        for row in sorted(current_domains[col]):
            board[row][col] = "Q"
            steps.append(f"Assign col {col} -> row {row}")

            # Prune attacked rows and diagonals from future columns.
            next_domains = [set(d) for d in current_domains]
            wipeout = False
            for future_col in range(col + 1, n):
                dist = future_col - col
                next_domains[future_col].discard(row)
                next_domains[future_col].discard(row - dist)
                next_domains[future_col].discard(row + dist)
                if not next_domains[future_col]:
                    wipeout = True
                    steps.append(
                        f"  Prune wipeout at col {future_col} after ({row}, {col}) -> backtrack"
                    )
                    break

            if not wipeout:
                backtrack(col + 1, next_domains)

            board[row][col] = "."

    backtrack(0, domains)
    return solutions, steps


def print_board(solution):
    for row in solution:
        print(row)
    print()


if __name__ == "__main__":
    N = 4

    bt_solutions, bt_steps = solve_n_queens_backtracking(N)
    print(f"=== {N}-QUEENS: BACKTRACKING ===")
    print(f"Found {len(bt_solutions)} solutions in {len(bt_steps)} search steps:")
    for i, sol in enumerate(bt_solutions, start=1):
        print(f"Solution {i}:")
        print_board(sol)

    fc_solutions, fc_steps = solve_n_queens_forward_checking(N)
    print(f"=== {N}-QUEENS: FORWARD CHECKING ===")
    print(f"Found {len(fc_solutions)} solutions in {len(fc_steps)} search steps:")
    for step in fc_steps:
        print(step)
    print()
    for i, sol in enumerate(fc_solutions, start=1):
        print(f"Solution {i}:")
        print_board(sol)
