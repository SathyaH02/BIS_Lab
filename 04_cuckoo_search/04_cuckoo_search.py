"""Clue: nests, Levy flights and abandonment of poor nests.
Pseudocode: initialize nests; generate a candidate by Levy flight;
replace a random nest if improved; abandon poor nests; repeat.
Adapt: replace cost() and bounds in the example. Use one coordinate per
decision variable. To maximize a score, minimize its negative. Add a
penalty or repair candidates for constraints beyond simple bounds.
"""

print("Name: Panchangam Sathya Hamsini | USN: 1BF24CS208")

import random
import math


def levy_step():
    beta = 1.5
    sigma = (
        math.gamma(1 + beta) * math.sin(math.pi * beta / 2)
        / (math.gamma((1 + beta) / 2) * beta * 2 ** ((beta - 1) / 2))
    ) ** (1 / beta)
    u = random.gauss(0, sigma)
    v = random.gauss(0, 1)
    return u / max(abs(v), 1e-12) ** (1 / beta)


def cuckoo_search(cost, bounds, nest_count=25, iterations=100):
    def new_nest():
        return [random.uniform(low, high) for low, high in bounds]

    nests = [new_nest() for _ in range(nest_count)]
    abandon_count = nest_count // 4

    for _ in range(iterations):
        source = random.choice(nests)
        candidate = []
        for value, (low, high) in zip(source, bounds):
            trial = value + 0.05 * (high - low) * levy_step()
            candidate.append(max(low, min(high, trial)))

        j = random.randrange(nest_count)
        if cost(candidate) < cost(nests[j]):
            nests[j] = candidate

        nests.sort(key=cost)
        for j in range(nest_count - abandon_count, nest_count):
            nests[j] = new_nest()

    return min(nests, key=cost)


if __name__ == "__main__":
    # Example: two decision variables with an optimum at (3, -2).
    def cost(position):
        x, y = position
        return (x - 3) ** 2 + (y + 2) ** 2

    bounds = [(-10, 10), (-10, 10)]
    best = cuckoo_search(cost, bounds)
    print("Best position:", best)
    print("Minimum found:", cost(best))
