"""Clue: ants choose route edges using pheromone and edge cost.
Pseudocode: initialize pheromone; build and score tours; evaporate
pheromone and reinforce short tours; repeat and return the best tour.
Adapt: pass a matrix of distances, times or costs. This template builds
a closed tour visiting every stop once. For an open route, remove the
return edge and enforce the required start/end points when choosing stops.
"""

print("Name: Panchangam Sathya Hamsini | USN: 1BF24CS208")

import math
import random


def ant_colony_tsp(distance, ants=20, iterations=50):
    n = len(distance)
    pheromone = [[1.0] * n for _ in range(n)]
    best_tour, best_cost = [], float("inf")

    for _ in range(iterations):
        tours = []
        for _ in range(ants):
            start = random.randrange(n)
            tour = [start]
            remaining = [city for city in range(n) if city != start]

            while remaining:
                current = tour[-1]
                weights = [
                    pheromone[current][city] / max(distance[current][city], 1e-9) ** 2
                    for city in remaining
                ]
                city = random.choices(remaining, weights=weights)[0]
                tour.append(city)
                remaining.remove(city)

            tour.append(start)
            length = sum(distance[a][b] for a, b in zip(tour, tour[1:]))
            tours.append((tour, length))
            if length < best_cost:
                best_tour, best_cost = tour, length

        for row in pheromone:
            for city in range(n):
                row[city] *= 0.8

        for tour, length in tours:
            deposit = 1 / max(length, 1e-9)
            for a, b in zip(tour, tour[1:]):
                pheromone[a][b] += deposit

    return best_tour, best_cost


if __name__ == "__main__":
    n = int(input("Number of cities: "))
    if n < 2:
        raise SystemExit("Enter at least two cities.")
    cities = []
    for i in range(n):
        x, y = map(float, input(f"City {i + 1} (x y): ").split())
        cities.append((x, y))

    distance = [[math.dist(a, b) for b in cities] for a in cities]
    tour, length = ant_colony_tsp(distance)
    print("Best tour:", " -> ".join(str(city + 1) for city in tour))
    print("Tour cost:", length)
