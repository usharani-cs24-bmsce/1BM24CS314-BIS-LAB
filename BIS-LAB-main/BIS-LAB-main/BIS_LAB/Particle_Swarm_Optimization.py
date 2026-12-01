
import random

# Objective function
def fitness(x):
    return -x**2 + 5*x + 20

# Parameters
num_particles = 9
iterations = 100
w = 0.5
c1 = 1
c2 = 1
lower_bound = -10
upper_bound = 10

# Initialize positions and velocities
positions = [
    random.uniform(lower_bound, upper_bound)
    for _ in range(num_particles)
]

velocities = [0.0] * num_particles

# Initialize personal best
pbest = positions.copy()
pbest_values = [fitness(x) for x in positions]

# Initialize global best
best_index = pbest_values.index(max(pbest_values))
gbest = pbest[best_index]

# Particle Swarm Optimization
for iteration in range(iterations):

    for i in range(num_particles):

        r1 = random.random()
        r2 = random.random()

        # Update velocity
        velocities[i] = (
            w * velocities[i]
            + c1 * r1 * (pbest[i] - positions[i])
            + c2 * r2 * (gbest - positions[i])
        )

        # Update position
        positions[i] += velocities[i]

        # Keep position within limits
        positions[i] = max(
            lower_bound, min(upper_bound, positions[i])
        )

        # Update personal best
        if fitness(positions[i]) > fitness(pbest[i]):
            pbest[i] = positions[i]

    # Update global best
    best_index = max(
        range(num_particles),
        key=lambda i: fitness(pbest[i])
    )

    gbest = pbest[best_index]

print("Best Position:", gbest)
print("Maximum Fitness:", fitness(gbest))
