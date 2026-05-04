import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

def visualize_maze(maze, start, goal, path=None):
    cmap = ListedColormap(['white', 'black', 'red', 'blue', 'green'])
    bounds = [0, 0.5, 1.5, 2.5, 3.5, 4.5]
    norm = plt.Normalize(bounds[0], bounds[-1])
    
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.imshow(maze, cmap=cmap, norm=norm)
    
    if path:
        path_y, path_x = zip(*path)
        ax.plot(path_x, path_y, color='green', linewidth=2, label='Path', alpha=0.7)
    
    ax.scatter(start[1], start[0], color='yellow', marker='o', s=100, label='Start', edgecolors='black', zorder=3)
    ax.scatter(goal[1], goal[0], color='purple', marker='o', s=100, label='Goal', edgecolors='black', zorder=3)
    
    ax.legend()
    ax.grid(True, alpha=0.3)
    plt.show()

def dfs(maze, start, goal):
    stack = [(start, [])]
    visited = set()
    
    while stack:
        current, path = stack.pop()
        x, y = current
        
        if current == goal:
            return path + [current]
        
        if current in visited:
            continue
        
        visited.add(current)
        
        for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            nx, ny = x + dx, y + dy
            if (0 <= nx < len(maze) and 0 <= ny < len(maze[0]) and maze[nx][ny] != 1):
                stack.append(((nx, ny), path + [current]))
    
    return None

maze = np.array([
    [0, 0, 0, 0, 0],
    [1, 1, 0, 1, 1],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 0, 0]
])

start = (0, 0)
goal = (4, 4)

path = dfs(maze, start, goal)

if path:
    print(f"Path found! The path has {len(path)} steps:")
    print(path)
else:
    print("No path exists from start to goal!")

visualize_maze(maze, start, goal, path)