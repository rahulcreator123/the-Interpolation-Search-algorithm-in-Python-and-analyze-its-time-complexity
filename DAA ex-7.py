import streamlit as st

# -------------------------------
# Check if placing a queen is safe
# -------------------------------
def is_safe(board, row, col):
    for prev_row in range(row):
        placed = board[prev_row]

        # Same column
        if placed == col:
            return False

        # Same diagonal
        if abs(prev_row - row) == abs(placed - col):
            return False

    return True


# -------------------------------
# Solve N-Queens using Backtracking
# -------------------------------
def solve_n_queens(n):
    board = [-1] * n
    solutions = []
    backtrack_count = [0]

    def backtrack(row):
        if row == n:
            solutions.append(board[:])
            return

        for col in range(n):
            if is_safe(board, row, col):
                board[row] = col
                backtrack(row + 1)
                board[row] = -1      # Undo move
                backtrack_count[0] += 1

    backtrack(0)
    return solutions, backtrack_count[0]


# -------------------------------
# Display Board
# -------------------------------
def display_board(solution, n):
    board = []

    for row in range(n):
        row_data = []
        for col in range(n):
            if solution[row] == col:
                row_data.append("♛")
            else:
                row_data.append("⬜")
        board.append(" ".join(row_data))

    return "\n".join(board)


# -------------------------------
# Streamlit UI
# -------------------------------
st.set_page_config(page_title="N-Queens Solver", layout="centered")

st.title("👑 N-Queens Problem using Backtracking")

st.write(
    "This application solves the N-Queens problem using the Backtracking algorithm."
)

n = st.slider("Select the value of N", 4, 10, 4)

if st.button("Solve"):
    with st.spinner("Finding solutions..."):
        solutions, backtracks = solve_n_queens(n)

    st.success("Completed!")

    st.subheader("Results")
    st.write(f"**Board Size (N):** {n}")
    st.write(f"**Total Solutions:** {len(solutions)}")
    st.write(f"**Backtracks:** {backtracks}")

    if n <= 6:
        st.subheader("Solutions")

        for i, solution in enumerate(solutions, start=1):
            st.markdown(f"### Solution {i}")
            st.code(display_board(solution, n), language="text")
            st.write(solution)
    else:
        st.info("Board display is limited to N ≤ 6 to keep the interface readable.")