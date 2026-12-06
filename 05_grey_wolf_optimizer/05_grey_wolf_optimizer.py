"""Clue: alpha, beta and delta wolves guide the pack.
Pseudocode: initialize wolves; rank the three leaders; update each wolf
using the average of its three leader-based positions; repeat.
Adapt: replace cost() and bounds in the example. Use one coordinate per
decision variable. To maximize a score, minimize its negative. Add a
penalty or repair candidates for constraints beyond simple bounds.
"""

print("Name: Panchangam Sathya Hamsini | USN: 1BF24CS208")

import random


def grey_wolf_optimizer(cost, bounds, wolf_count=25, iterations=80):
    wolves = [
        [random.uniform(low, high) for low, high in bounds]
        for _ in range(wolf_count)
    ]
    best = min(wolves, key=cost)

    for step in range(iterations):
        leaders = sorted(wolves, key=cost)[:3]
        a = 2 * (1 - step / max(1, iterations - 1))
        next_wolves = []

        for wolf in wolves:
            position = []
            for j, (low, high) in enumerate(bounds):
                proposals = []
                for leader in leaders:
                    A = 2 * a * random.random() - a
                    C = 2 * random.random()
                    distance = abs(C * leader[j] - wolf[j])
                    proposals.append(leader[j] - A * distance)

                value = sum(proposals) / 3
                position.append(max(low, min(high, value)))
            next_wolves.append(position)

        wolves = next_wolves
        best = min(best, min(wolves, key=cost), key=cost)

    return best


if __name__ == "__main__":
    # Example: two decision variables with an optimum at (3, -2).
    def cost(position):
        x, y = position
        return (x - 3) ** 2 + (y + 2) ** 2

    bounds = [(-10, 10), (-10, 10)]
    best = grey_wolf_optimizer(cost, bounds)
    print("Best position:", best)
    print("Minimum found:", cost(best))
