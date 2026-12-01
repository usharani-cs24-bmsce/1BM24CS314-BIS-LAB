
import numpy as np
import math

# Objective function
def fitness(x):
    return x[0]**2 + x[1]**2

# Parameters
num_nests = 15
iterations = 100
pa = 0.25
lower_bound = -10
upper_bound = 10
dimensions = 2
beta = 1.5
step_size = 0.01

# Levy flight function
def levy_flight():
    sigma = (
        math.gamma(1 + beta) * math.sin(math.pi * beta / 2) /
        (math.gamma((1 + beta) / 2) * beta *
         2 ** ((beta - 1) / 2))
    ) ** (1 / beta)

    u = np.random.normal(0, sigma, dimensions)
    v = np.random.normal(0, 1, dimensions)

    return u / (np.abs(v) ** (1 / beta))

# Initialize nests
nests = np.random.uniform(
    lower_bound, upper_bound,
    (num_nests, dimensions)
)

scores = np.array([fitness(x) for x in nests])

# Cuckoo Search Algorithm
for iteration in range(iterations):

    # Generate new solutions using Levy flights
    for i in range(num_nests):

        new_solution = nests[i] + step_size * levy_flight()

        new_solution = np.clip(
            new_solution, lower_bound, upper_bound
        )

        new_fitness = fitness(new_solution)

        # Select a random nest
        j = np.random.randint(num_nests)

        # Replace if new solution is better
        if new_fitness < scores[j]:
            nests[j] = new_solution
            scores[j] = new_fitness

    # Abandon a fraction of poor nests
    abandon_count = int(pa * num_nests)

    worst_indices = np.argsort(scores)[-abandon_count:]

    for i in worst_indices:
        nests[i] = np.random.uniform(
            lower_bound, upper_bound, dimensions
        )
        scores[i] = fitness(nests[i])

# Find the best nest
best_index = np.argmin(scores)

print("Best Solution:", nests[best_index])
print("Minimum Fitness:", scores[best_index])
