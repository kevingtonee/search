import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from collections import deque

def bfs(maze, start, goal):
    queue = deque([(start, [start])])
    visited = set([start])

    while queue:
        current, path = queue.popleft()
        x, y = current

        if current == goal:
            return path

        for dx, dy in [(0,1), (0,-1), (1,0), (-1,0)]:
            nx, ny = x + dx, y + dy
            neighbor = (nx, ny)

            if (0 <= nx < len(maze) and
                0 <= ny < len(maze[0]) and
                maze[nx][ny] == 0 and
                neighbor not in visited):

                visited.add(neighbor)
                queue.append((neighbor, path + [neighbor]))

    return None

def visualize_maze(maze, start, goal, path=None):
    plt.imshow(maze, cmap='gray')

    # Start & Goal
    plt.scatter(start[1], start[0], color='green', s=100, label='Start')
    plt.scatter(goal[1], goal[0], color='red', s=100, label='Goal')

    # Path
    if path:
        for node in path:
            plt.scatter(node[1], node[0], color='blue', s=50)

    plt.legend()
    plt.title("Maze BFS Solver")
    plt.show()

maze = np.array([
    [0, 0, 0, 0, 0],
    [1, 1, 0, 1, 1],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 0, 0]
])

start = (0, 0)
goal = (4, 4)

path = bfs(maze, start, goal)

visualize_maze(maze, start, goal, path)