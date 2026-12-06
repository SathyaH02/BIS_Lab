"""Clue: particles, velocity, personal best and global best.
Pseudocode: initialize positions and velocities; update velocity and position;
update personal bests and the global best; repeat.
Adapt: replace cost() and bounds in the example. Use one coordinate per
decision variable. To maximize a score, minimize its negative. Add a
penalty or repair candidates for constraints beyond simple bounds.
"""

print("Name: Panchangam Sathya Hamsini | USN: 1BF24CS208")

import random


def particle_swarm(cost, bounds, particles=25, iterations=80):
    positions = [
        [random.uniform(low, high) for low, high in bounds]
        for _ in range(particles)
    ]
    velocities = [[0.0] * len(bounds) for _ in positions]
    pbest = [position.copy() for position in positions]
    gbest = min(pbest, key=cost).copy()

    for _ in range(iterations):
        for i, position in enumerate(positions):
            for j, (low, high) in enumerate(bounds):
                inertia = 0.5 * velocities[i][j]
                cognitive = 1.5 * random.random() * (pbest[i][j] - position[j])
                social = 1.5 * random.random() * (gbest[j] - position[j])
                velocities[i][j] = inertia + cognitive + social
                position[j] = max(low, min(high, position[j] + velocities[i][j]))

            if cost(position) < cost(pbest[i]):
                pbest[i] = position.copy()

        gbest = min(pbest, key=cost).copy()

    return gbest


if __name__ == "__main__":
    # Example: two decision variables with an optimum at (3, -2).
    def cost(position):
        x, y = position
        return (x - 3) ** 2 + (y + 2) ** 2

    bounds = [(-10, 10), (-10, 10)]
    best = particle_swarm(cost, bounds)
    print("Best position:", best)
    print("Minimum found:", cost(best))
