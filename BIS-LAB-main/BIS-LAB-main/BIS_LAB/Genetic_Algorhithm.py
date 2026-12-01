
import random

# Fitness function
def fitness(chromosome):
    x = int(chromosome, 2)
    return x ** 2

# Parameters
population_size = 10
chromosome_length = 5
generations = 50
mutation_rate = 0.1

# Initialize population
population = [
    ''.join(random.choice('01') for _ in range(chromosome_length))
    for _ in range(population_size)
]

# Genetic Algorithm
for generation in range(generations):

    # Sort population according to fitness
    population.sort(key=fitness, reverse=True)

    # Select two best parents
    parent1 = population[0]
    parent2 = population[1]

    # Crossover
    point = random.randint(1, chromosome_length - 1)
    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]

    # Mutation
    def mutate(child):
        bits = list(child)
        for i in range(len(bits)):
            if random.random() < mutation_rate:
                bits[i] = '1' if bits[i] == '0' else '0'
        return ''.join(bits)

    child1 = mutate(child1)
    child2 = mutate(child2)

    # Create next generation
    population = population[:population_size - 2]
    population.extend([child1, child2])

# Find best chromosome
best = max(population, key=fitness)

print("Best Chromosome:", best)
print("Best Solution:", int(best, 2))
print("Maximum Fitness:", fitness(best))
