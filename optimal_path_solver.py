import heapq

def solve_grid(grid, start_pos, end_pos, directions="4-way"):
    rows = len(grid)
    cols = len(grid[0])
    
    start_r, start_c = start_pos
    end_r, end_c = end_pos
    
    # Priority Queue stores: (current_total_cost, x, y, path_history)
    start_cost = grid[start_r][start_c]
    pq = [(start_cost, start_r, start_c, [start_pos])]
    
    # Visited dict stores minimum cost to reach a cell
    min_costs = {}
    min_costs[start_pos] = start_cost
    
    while pq:
        cost, r, c, path = heapq.heappop(pq)
        
        # If we reached the destination, we're done
        if (r, c) == end_pos:
            return cost, path
        
        # Check if we found a cheaper way to this cell already (pruning)
        if cost > min_costs.get((r, c), float('inf')):
            continue
            
        # Define moves based on mode
        if directions == "2-way-down-right":
            moves = [(0, 1), (1, 0)] # Right, Down
        elif directions == "2-way-up-right":
            moves = [(0, 1), (-1, 0)] # Right, Up
        else:
            # 4-way
            moves = [(0, 1), (1, 0), (0, -1), (-1, 0)] # Right, Down, Left, Up
            
        for dr, dc in moves:
            nr, nc = r + dr, c + dc
            
            if 0 <= nr < rows and 0 <= nc < cols:
                new_cost = cost + grid[nr][nc]
                
                # If this is a better path to the neighbor, add to PQ
                if new_cost < min_costs.get((nr, nc), float('inf')):
                    min_costs[(nr, nc)] = new_cost
                    new_path = path + [(nr, nc)]
                    heapq.heappush(pq, (new_cost, nr, nc, new_path))
                    
    return float('inf'), []

# The grid from the image
grid = [
    [2, 3, 5, 7, 1],
    [8, 9, 0, 1, 3],
    [0, 3, 4, 1, 2],
    [9, 2, 1, 3, 5],
    [2, 2, 3, 4, 5]
]

# Scenario 1: Top-Left (0,0) to Bottom-Right (4,4)
start_1 = (0, 0)
end_1 = (4, 4)
print(f"--- Scenario 1: {start_1} to {end_1} ---")
cost_4, path_4 = solve_grid(grid, start_1, end_1, "4-way")
print(f"4-way Min Value: {cost_4}")
# print(f"Path: {path_4}")

# Scenario 2: Bottom-Left (4,0) to Top-Right (0,4)
start_2 = (4, 0)
end_2 = (0, 4)
print(f"\n--- Scenario 2: {start_2} to {end_2} ---")

print("Solving for 4-way movement:")
cost_4_new, path_4_new = solve_grid(grid, start_2, end_2, "4-way")
print(f"Minimum Value: {cost_4_new}")
print(f"Path: {path_4_new}")

print("\nSolving for 2-way movement (Up/Right only):")
cost_2_new, path_2_new = solve_grid(grid, start_2, end_2, "2-way-up-right")
print(f"Minimum Value: {cost_2_new}")
print(f"Path: {path_2_new}")
