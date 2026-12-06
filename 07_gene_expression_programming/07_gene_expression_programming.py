"""Clue: a fixed-length gene with a head and tail decodes to an expression.
Pseudocode: generate genes; decode each to a tree; score the expressions;
select, cross and mutate genes; keep the best expression and repeat.
Adapt: set the variables, constants and scoring function for the task.
The example uses symbolic regression with mean squared error.
"""

print("Name: Panchangam Sathya Hamsini | USN: 1BF24CS208")

import operator
import random

FUNCTIONS = {"+": operator.add, "-": operator.sub, "*": operator.mul}
HEAD_SIZE = 6
TAIL_SIZE = HEAD_SIZE + 1  # Correct for binary operators.


def decode(gene):
    children = {}
    i, next_child = 0, 1
    while i < next_child:
        if gene[i] in FUNCTIONS:
            children[i] = (next_child, next_child + 1)
            next_child += 2
        i += 1
    return children


def evaluate(gene, children, values, index=0):
    symbol = gene[index]
    if index not in children:
        return values[symbol]

    left, right = children[index]
    a = evaluate(gene, children, values, left)
    b = evaluate(gene, children, values, right)
    return FUNCTIONS[symbol](a, b)


def expression(gene, children, index=0):
    if index not in children:
        return gene[index]
    left, right = children[index]
    a = expression(gene, children, left)
    b = expression(gene, children, right)
    return f"({a} {gene[index]} {b})"


def gene_expression_programming(terminals, score, size=50, generations=100):
    gene_size = HEAD_SIZE + TAIL_SIZE
    head_symbols = list(FUNCTIONS) + terminals

    def choices(i):
        return head_symbols if i < HEAD_SIZE else terminals

    def cost(gene):
        return score(gene, decode(gene))

    population = [
        [random.choice(choices(i)) for i in range(gene_size)]
        for _ in range(size)
    ]

    for _ in range(generations):
        next_population = [min(population, key=cost)]
        while len(next_population) < size:
            first = min(random.sample(population, 3), key=cost)
            second = min(random.sample(population, 3), key=cost)
            cut = random.randrange(1, gene_size)
            child = first[:cut] + second[cut:]

            if random.random() < 0.3:
                i = random.randrange(gene_size)
                child[i] = random.choice(choices(i))

            next_population.append(child)
        population = next_population

    return min(population, key=cost)


if __name__ == "__main__":
    n = int(input("Number of training examples: "))
    if n < 1:
        raise SystemExit("Enter at least one training example.")
    examples = []
    for i in range(n):
        x, target = map(float, input(f"Example {i + 1} (x target): ").split())
        examples.append(({"x": x, "1": 1, "2": 2}, target))

    def mean_squared_error(gene, children):
        return sum(
            (evaluate(gene, children, values) - target) ** 2
            for values, target in examples
        ) / len(examples)

    best = gene_expression_programming(["x", "1", "2"], mean_squared_error)
    tree = decode(best)
    print("Best gene:", " ".join(best))
    print("Expression:", expression(best, tree))
    print("Mean squared error:", mean_squared_error(best, tree))
