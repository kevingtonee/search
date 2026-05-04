import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import heapq



def visualize_maze(maze, start, goal, path=None):
    cmap = ListedColormap(['white', 'black', 'green', 'blue'])

    fig, ax = plt.subplots(figsize=(6, 6))
    ax.imshow(maze, cmap=cmap)

    # draw path
    if path:
        py, px = zip(*path)
        ax.plot(px, py, color='red', linewidth=2)

    # start and goal
    ax.scatter(start[1], start[0], color='yellow', s=100, label="Start")
    ax.scatter(goal[1], goal[0], color='purple', s=100, label="Goal")

    ax.legend()
    plt.grid(True)
    plt.show()



def ucs(maze, start, goal):
    pq = [(0, start, [])]  # (cost, position, path)
    visited = {start: 0}

    moves = [(0,1), (0,-1), (1,0), (-1,0)]

    while pq:
        cost, (x, y), path = heapq.heappop(pq)

        # goal reached
        if (x, y) == goal:
            return path + [(x, y)], cost

        # skip worse paths
        if cost > visited.get((x, y), float('inf')):
            continue

        for dx, dy in moves:
            nx, ny = x + dx, y + dy

            # check boundaries + walls
            if 0 <= nx < len(maze) and 0 <= ny < len(maze[0]):
                if maze[nx][ny] == 1:  # wall
                    continue

                new_cost = cost + 1
                new_pos = (nx, ny)

                if new_cost < visited.get(new_pos, float('inf')):
                    visited[new_pos] = new_cost
                    heapq.heappush(pq, (new_cost, new_pos, path + [(x, y)]))

    return None, None



maze = np.array([
    [0, 0, 0, 0, 0],
    [1, 1, 0, 1, 1],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 0, 0]
])

start = (0, 0)
goal = (4, 4)

# run UCS
path, cost = ucs(maze, start, goal)

print("Path:", path)
print("Cost:", cost)

# visualize result
visualize_maze(maze, start, goal, path)