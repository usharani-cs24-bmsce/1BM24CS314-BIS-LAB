
import numpy as np

# Objective function
def fitness(wolf):
    x1, x2 = wolf
    return (x1 - 5)**2 + (x2 - 2)**2

# Parameters
num_wolves = 12
iterations = 100
dimensions = 2
lower_bound = -10
upper_bound = 10

# Initialize wolf positions
wolves = np.random.uniform(
    lower_bound, upper_bound,
    (num_wolves, dimensions)
)

# Grey Wolf Optimizer
for iteration in range(iterations):

    # Calculate fitness
    scores = np.array([fitness(wolf) for wolf in wolves])

    # Identify Alpha, Beta and Delta
    sorted_indices = np.argsort(scores)

    alpha = wolves[sorted_indices[0]].copy()
    beta = wolves[sorted_indices[1]].copy()
    delta = wolves[sorted_indices[2]].copy()

    # Decrease a from 2 to 0
    a = 2 - 2 * iteration / iterations

    # Update wolf positions
    for i in range(num_wolves):

        X = wolves[i].copy()

        r1 = np.random.rand(dimensions)
        r2 = np.random.rand(dimensions)
        A1 = 2 * a * r1 - a
        C1 = 2 * r2
        D_alpha = np.abs(C1 * alpha - X)
        X1 = alpha - A1 * D_alpha

        r1 = np.random.rand(dimensions)
        r2 = np.random.rand(dimensions)
        A2 = 2 * a * r1 - a
        C2 = 2 * r2
        D_beta = np.abs(C2 * beta - X)
        X2 = beta - A2 * D_beta

        r1 = np.random.rand(dimensions)
        r2 = np.random.rand(dimensions)
        A3 = 2 * a * r1 - a
        C3 = 2 * r2
        D_delta = np.abs(C3 * delta - X)
        X3 = delta - A3 * D_delta

        # Calculate new position
        wolves[i] = (X1 + X2 + X3) / 3

        # Apply search space limits
        wolves[i] = np.clip(
            wolves[i], lower_bound, upper_bound
        )

# Find best wolf
scores = np.array([fitness(wolf) for wolf in wolves])
best_index = np.argmin(scores)

print("Best Solution:", wolves[best_index])
print("Minimum Fitness:", scores[best_index])
