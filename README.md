# Optimal Path Pathfinder & Visualizer

A collection of scripts and a web-based visualizer demonstrating the "Optimal Path" problem (finding the path with the lowest sum of values in a grid).

## What is this?

This project explores **Dynamic Programming** and **Dijkstra's Algorithm** to solve grid-based pathfinding problems. It was created to demonstrate how algorithms can avoid "wasting work" by using memoization and table-filling techniques instead of brute-force recursion.

### Contents

1.  **`optimal_path_solver.py`**: A Python script that solves specific 5x5 grid challenges (like the one found in technical interviews) using Dijkstra's Algorithm.
2.  **`large_grid_dp.py`**: A classic Dynamic Programming demonstration that generates a random 20x20 grid and solves it instantly, showing the efficiency difference between O(2^n) and O(n*m).
3.  **`visualizer/`**: A beautiful, interactive web app (HTML/CSS/JS) that visualizes the Dynamic Programming "table filling" process in real-time.

## How to Run

### Python Solvers
```bash
# Solve the specific 5x5 challenge
python3 optimal_path_solver.py

# Run the 20x20 Dynamic Programming demo
python3 large_grid_dp.py
```

### Web Visualizer
To view the visualizer, can simply open `visualizer/index.html` in your browser, or run a simple python server:

```bash
cd visualizer
python3 -m http.server 8080
# Open http://localhost:8080
```

## The "Why"
This project serves as a visual proof of why Dynamic Programming is essential for large-scale optimization problems.

> "The trick to avoiding wasted work is simple: Don't look at the whole path. Just look at the previous step."
