"""Clue: chromosomes, selection, crossover and mutation.
Pseudocode: initialize chromosomes; score them; keep the best;
select parents, cross and mutate to refill the population; repeat.
Adapt: edit the gene choices and cost. For maximization, return negative
profit. For constraints, add a penalty or reject/repair invalid children.
For permutations, use order-preserving crossover and swap mutation.
"""

print("Name: Panchangam Sathya Hamsini | USN: 1BF24CS208")

import random


def genetic_algorithm(gene_choices, cost, size=40, generations=80):
    population = [
        [random.choice(choices) for choices in gene_choices]
        for _ in range(size)
    ]

    for _ in range(generations):
        next_population = [min(population, key=cost)]
        while len(next_population) < size:
            first = min(random.sample(population, 3), key=cost)
            second = min(random.sample(population, 3), key=cost)
            cut = random.randint(1, len(gene_choices))
            child = first[:cut] + second[cut:]

            if random.random() < 0.15:
                i = random.randrange(len(child))
                child[i] = random.choice(gene_choices[i])

            next_population.append(child)
        population = next_population

    return min(population, key=cost)


if __name__ == "__main__":
    # Example: choose projects to maximize profit within a budget.
    costs = [int(x) for x in input("Project costs: ").split()]
    profits = [int(x) for x in input("Project profits: ").split()]
    budget = int(input("Budget: "))
    if not costs or len(costs) != len(profits) or budget < 0 or min(costs) < 0:
        raise SystemExit("Enter matching project lists and nonnegative costs/budget.")

    def cost(bits):
        spending = sum(bit * price for bit, price in zip(bits, costs))
        profit = sum(bit * value for bit, value in zip(bits, profits))
        return -profit + (1 + sum(abs(p) for p in profits)) * max(0, spending - budget)

    best = genetic_algorithm([[0, 1] for _ in costs], cost)
    print("Selected projects:", [i + 1 for i, bit in enumerate(best) if bit])
    print("Total cost:", sum(bit * price for bit, price in zip(best, costs)))
    print("Total profit:", sum(bit * value for bit, value in zip(best, profits)))
