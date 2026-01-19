import random

# 1. Setup a large grid (20x20)
# We use random numbers between 1 and 9
ROWS = 20
COLS = 20
grid = [[random.randint(1, 9) for _ in range(COLS)] for _ in range(ROWS)]

def print_grid(g):
    for row in g:
        print(" ".join(str(x) for x in row))

print("--- 20x20 Grid Generated (Random) ---\n")
# print_grid(grid) 
# (Hiding the full print because it's huge, but the code works on it)

# ---------------------------------------------------------
# THE ISSUE: "Wasting Work" (Recursion / Brute Force)
# ---------------------------------------------------------
# If you tried to solve this by checking every single path:
# At every square, you split into 2 paths (Right and Down).
# For a 20x20 grid, the number of paths is roughly "40 choose 20"
# which is 137,846,528,820 paths.
# A computer checking them one by one would take hours or days.
#
# BUT, notice that many paths merge back together.
# Path A: Right -> Down
# Path B: Down -> Right
# Both end up at (1,1). We don't need to track them separately from then on.
# We just need to know which one was CHEAPER to get to (1,1).

# ---------------------------------------------------------
# THE SOLUTION: Dynamic Programming (Table Filling)
# ---------------------------------------------------------
# We build a "cost table" of the same size.
# cost_table[row][col] = The cheapest cost to reach this cell.
#
# Rule:
# Cost to reach (r, c) = Value at (r, c) + MIN( Cost to reach top neighbor, Cost to reach left neighbor )

def solve_with_dp(grid):
    R = len(grid)
    C = len(grid[0])
    
    # Create an empty table initialized with 0s
    dp = [[0] * C for _ in range(R)]
    
    # Calculate costs
    for r in range(R):
        for c in range(C):
            current_cell_value = grid[r][c]
            
            if r == 0 and c == 0:
                # Start point
                dp[r][c] = current_cell_value
            elif r == 0:
                # Top row: Can only come from the Left
                dp[r][c] = current_cell_value + dp[r][c-1]
            elif c == 0:
                # Left column: Can only come from Above
                dp[r][c] = current_cell_value + dp[r-1][c]
            else:
                # Middle: Come from Above OR Left (whichever is cheaper)
                cost_from_top = dp[r-1][c]
                cost_from_left = dp[r][c-1]
                dp[r][c] = current_cell_value + min(cost_from_top, cost_from_left)
                
    return dp

# Run the solution
dp_table = solve_with_dp(grid)
min_cost = dp_table[ROWS-1][COLS-1]

print(f"Calculation Complete.")
print(f"Minimum cost to traverse 20x20 grid: {min_cost}")
print("\nFirst 5x5 corner of the DP Table (Cumulative Costs):")
for r in range(5):
    print(dp_table[r][:5])
    
print("\nBy remembering the best cost for each cell, we only did ~400 operations (20x20).")
print("Instead of ~137 billion operations.")
