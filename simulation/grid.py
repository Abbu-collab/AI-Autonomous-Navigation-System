import numpy as np
import random

def create_grid(size=10):
    grid = np.zeros((size, size))

    # Random obstacles
    for _ in range(20):
        x, y = random.randint(0, size-1), random.randint(0, size-1)
        grid[x][y] = 1

    start = (0, 0)
    goal = (size-1, size-1)

    grid[start] = 0
    grid[goal] = 0

    return grid, start, goal