
import numpy as np

# Objective function
def fitness(x):
    return (x - 2) ** 2

# Parameters
grid_size = 10
iterations = 100
lower_bound = -10
upper_bound = 10

# Initialize cells randomly
grid = np.random.uniform(
    lower_bound, upper_bound, (grid_size, grid_size)
)

# Parallel Cellular Algorithm
for iteration in range(iterations):

    new_grid = grid.copy()

    for i in range(grid_size):
        for j in range(grid_size):

            # Get neighboring cells (3x3 neighborhood)
            neighbors = []

            for di in [-1, 0, 1]:
                for dj in [-1, 0, 1]:
                    ni = (i + di) % grid_size
                    nj = (j + dj) % grid_size
                    neighbors.append(grid[ni][nj])

            # Select the best neighboring solution
            best_neighbor = min(neighbors, key=fitness)

            # Generate a small random variation
            candidate = best_neighbor + np.random.normal(0, 0.1)

            candidate = np.clip(
                candidate, lower_bound, upper_bound
            )

            # Keep the better solution
            if fitness(candidate) < fitness(grid[i][j]):
                new_grid[i][j] = candidate
            else:
                new_grid[i][j] = grid[i][j]

    # Update all cells simultaneously
    grid = new_grid

# Find the best cell
best_solution = min(grid.flatten(), key=fitness)

print("Best Solution:", best_solution)
print("Minimum Fitness:", fitness(best_solution))
