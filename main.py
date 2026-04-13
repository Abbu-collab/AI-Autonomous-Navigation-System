from simulation.grid import create_grid
from src.path_planning.astar import astar
from src.navigation.move import move_agent
from simulation.visualize import visualize

def main():
    grid, start, goal = create_grid()

    path = astar(grid, start, goal)

    if path:
        print("Path found!")
        move_agent(grid, path)
        visualize(grid, path, start, goal)
    else:
        print("No path found")

if __name__ == "__main__":
    main()