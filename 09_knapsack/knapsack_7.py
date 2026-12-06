print("Name: Panchangam Sathya Hamsini | USN: 1BF24CS208")

import random

# Items: (weight, value)
items = {
    "I1": (6, 30),
    "I2": (3, 14),
    "I3": (4, 16)
}

capacity = 10
penalty_factor = 10

# --- Fitness Function ---
def fitness(expression):
    # expression is a list of item names, e.g. ["I1","I3"]
    total_weight = sum(items[i][0] for i in expression)
    total_value = sum(items[i][1] for i in expression)
    excess = max(0, total_weight - capacity)
    penalty = penalty_factor * excess
    return total_value - penalty

# --- Initialize Population ---
def init_population(size):
    all_items = list(items.keys())
    population = []
    for _ in range(size):
        expr = random.sample(all_items, random.randint(1, len(all_items)))
        population.append(expr)
    return population

# --- Selection ---
def selection(pop):
    return max(pop, key=fitness)

# --- Crossover (swap sub-expressions) ---
def crossover(p1, p2):
    cut1 = random.randint(0, len(p1)-1)
    cut2 = random.randint(0, len(p2)-1)
    child1 = p1[:cut1] + p2[cut2:]
    child2 = p2[:cut2] + p1[cut1:]
    # remove duplicates
    child1 = list(set(child1))
    child2 = list(set(child2))
    return child1, child2

# --- Mutation (add/remove item) ---
def mutate(expr):
    all_items = list(items.keys())
    if random.random() < 0.5 and expr:  # remove
        expr.remove(random.choice(expr))
    else:  # add
        expr.append(random.choice(all_items))
        expr = list(set(expr))
    return expr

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
population = init_population(4)
print("Initial Population:", population)
for expr in population:
    print(expr, "Fitness:", fitness(expr))

for gen in range(2):
    population = one_generation(population)
    print(f"\nGeneration {gen+1}:")
    for expr in population:
        print(expr, "Fitness:", fitness(expr))

best = selection(population)
print("\nBest Allocation (Expression):", best, "Fitness:", fitness(best))
