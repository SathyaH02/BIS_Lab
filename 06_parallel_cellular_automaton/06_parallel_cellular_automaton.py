"""Clue: a grid of cells updates from local neighbors in synchronized steps.
Pseudocode: read the grid; for each generation, compute every new
cell from the old grid; replace the grid after all cells are computed.
Adapt: change next_cell() for the application and edit neighbors if
needed. This example uses Conway's Game of Life with fixed dead borders.
"""

print("Name: Panchangam Sathya Hamsini | USN: 1BF24CS208")

def next_cell(current, live_neighbors):
    return int(live_neighbors == 3 or (current == 1 and live_neighbors == 2))


def step(grid, rule):
    rows, cols = len(grid), len(grid[0])
    next_grid = [[0] * cols for _ in range(rows)]

    for row in range(rows):
        for col in range(cols):
            live_neighbors = 0
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    if dr == dc == 0:
                        continue
                    r, c = row + dr, col + dc
                    if 0 <= r < rows and 0 <= c < cols:
                        live_neighbors += grid[r][c]

            next_grid[row][col] = rule(grid[row][col], live_neighbors)

    return next_grid


if __name__ == "__main__":
    rows, cols = map(int, input("Rows columns: ").split())
    if rows < 1 or cols < 1:
        raise SystemExit("Enter positive grid dimensions.")

    grid = []
    for i in range(rows):
        row = input(f"Row {i + 1} ({cols} binary digits): ").strip()
        if len(row) != cols or any(cell not in "01" for cell in row):
            raise SystemExit("Each row must have the specified number of binary digits.")
        grid.append([int(cell) for cell in row])

    generations = int(input("Generations: "))
    if generations < 0:
        raise SystemExit("Enter a nonnegative number of generations.")

    for generation in range(generations + 1):
        print("Generation", generation)
        for row in grid:
            print("".join(map(str, row)))
        if generation < generations:
            grid = step(grid, next_cell)
