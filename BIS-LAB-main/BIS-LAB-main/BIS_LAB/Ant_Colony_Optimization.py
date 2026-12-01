
import numpy as np
import random

# Distance matrix between five cities
distance = np.array([
    [0, 100, 150, 200, 120],
    [100, 0, 60, 180, 110],
    [150, 60, 0, 70, 130],
    [200, 180, 70, 0, 150],
    [120, 110, 130, 150, 0]
], dtype=float)

# Parameters
num_cities = len(distance)
num_ants = 5
iterations = 100
alpha = 1
beta = 2
evaporation = 0.5
Q = 100

# Initialize pheromone and visibility
pheromone = np.ones((num_cities, num_cities))
visibility = np.zeros_like(distance)

for i in range(num_cities):
    for j in range(num_cities):
        if distance[i][j] != 0:
            visibility[i][j] = 1 / distance[i][j]

# Create a tour for each ant
def create_tour(start):
    tour = [start]
    unvisited = list(range(num_cities))
    unvisited.remove(start)

    while unvisited:
        current = tour[-1]

        probabilities = []

        for city in unvisited:
            value = (
                pheromone[current][city] ** alpha
                * visibility[current][city] ** beta
            )
            probabilities.append(value)

        total = sum(probabilities)
        probabilities = [p / total for p in probabilities]

        next_city = random.choices(
            unvisited, weights=probabilities
        )[0]

        tour.append(next_city)
        unvisited.remove(next_city)

    tour.append(start)
    return tour

# Calculate total distance
def tour_length(tour):
    total = 0

    for i in range(len(tour) - 1):
        total += distance[tour[i]][tour[i + 1]]

    return total

# Ant Colony Optimization
best_tour = None
best_distance = float('inf')

for iteration in range(iterations):

    all_tours = []

    for ant in range(num_ants):
        start = random.randint(0, num_cities - 1)

        tour = create_tour(start)
        length = tour_length(tour)

        all_tours.append((tour, length))

        if length < best_distance:
            best_distance = length
            best_tour = tour

    # Pheromone evaporation
    pheromone *= (1 - evaporation)

    # Pheromone deposit
    for tour, length in all_tours:
        for i in range(len(tour) - 1):
            a = tour[i]
            b = tour[i + 1]

            pheromone[a][b] += Q / length
            pheromone[b][a] += Q / length

print("Best Tour:", best_tour)
print("Minimum Distance:", best_distance)
