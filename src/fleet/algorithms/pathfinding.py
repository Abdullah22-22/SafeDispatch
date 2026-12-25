from collections import deque
from fleet.domain.grid import Grid
from fleet.domain.position import Position

# =========================
# PATHFINDING
# Finds the shortest path between
# two cells on the map
# =========================


# Walk back from goal to start, then reverse the path
def build_path(
    came_from: dict[Position, Position | None], goal: Position
) -> list[Position]:
    path = []
    current = goal

    while current is not None:
        path.append(current)
        current = came_from[current]

    path.reverse()
    return path


# Find the shortest path from start to goal
def bfs(grid: Grid, start: Position, goal: Position) -> list[Position] | None:
    queue = deque([start])
    came_from = {start: None}

    while queue:
        current = queue.popleft()

        if current == goal:
            return build_path(came_from, goal)

        for cell in grid.neighbours(current):
            if cell not in came_from:
                came_from[cell] = current
                queue.append(cell)

    return None
