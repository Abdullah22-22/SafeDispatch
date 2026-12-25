# =========================
# DISTANCE MAP
# Finds how far each cell is from the
# nearest charger
# =========================
from collections import deque

from fleet.domain.grid import Grid
from fleet.domain.position import Position


# Count the steps from every cell to its nearest source
def multi_source_bfs(grid: Grid, sources: list[Position]) -> dict[Position, int]:
    distances = {}
    queue = deque()

    for source in sources:
        distances[source] = 0
        queue.append(source)

    while queue:
        current = queue.popleft()

        for cell in grid.neighbours(current):
            if cell not in distances:
                distances[cell] = distances[current] + 1
                queue.append(cell)

    return distances
