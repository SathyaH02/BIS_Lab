print("Name: Panchangam Sathya Hamsini | USN: 1BF24CS208")

import random

# Resource capacities
capacity = [7, 5]   # R1=7, R2=5

# Tasks: (R1 demand, R2 demand)
tasks = {
    "T1": (3, 2),
    "T2": (2, 1),
    "T3": (4, 3)
}

# --- Fitness Function ---
def fitness(chromosome):
    # chromosome is a binary list like [1,0,1]
    total_r1 = sum(tasks[f"T{i+1}"][0] for i in range(len(chromosome)) if chromosome[i] == 1)
    total_r2 = sum(tasks[f"T{i+1}"][1] for i in range(len(chromosome)) if chromosome[i] == 1)

    # excess demand
    excess_r1 = max(0, total_r1 - capacity[0])
    excess_r2 = max(0, total_r2 - capacity[1])

    penalty = excess_r1 + excess_r2   # linear penalty
    return 1 / (1 + penalty)          # fitness score

# --- Initialize Population ---
def init_population(size, num_tasks):
    population = []
    for _ in range(size):
        chromosome = [random.randint(0,1) for _ in range(num_tasks)]
        population.append(chromosome)
    return population

# --- Selection ---
def selection(pop):
    return max(pop, key=fitness)

# --- Crossover ---
def crossover(p1, p2):
    point = random.randint(1, len(p1)-1)
    child1 = p1[:point] + p2[point:]
    child2 = p2[:point] + p1[point:]
    return child1, child2

# --- Mutation ---
def mutate(chromosome):
    idx = random.randint(0, len(chromosome)-1)
    chromosome[idx] = 1 - chromosome[idx]  # flip bit
    return chromosome

# --- One Generation ---
def one_generation(pop):
    new_pop = []
    for _ in range(len(pop)//2):
        p1, p2 = selection(pop), selection(pop)
        c1, c2 = crossover(p1, p2)
        new_pop.append(mutate(c1))
        new_pop.append(mutate(c2))
    return new_pop

# --- Run Example ---
population = init_population(4, 3)
print("Initial Population:")
for chrom in population:
    print(chrom, "Fitness:", fitness(chrom))

for gen in range(2):
    population = one_generation(population)
    print(f"\nGeneration {gen+1}:")
    for chrom in population:
        print(chrom, "Fitness:", fitness(chrom))

best = selection(population)
print("\nBest Allocation:", best, "Fitness:", fitness(best))
