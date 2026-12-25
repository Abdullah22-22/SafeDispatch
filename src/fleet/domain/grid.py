from fleet.domain.position import Position

BLOCKED = "#"
CHARGER = "C"


# =========================
# GRID CLASS
# The city map: knows where robots can move
# and where the chargers are
# =========================
class Grid:
    def __init__(self, rows: list[str]) -> None:
        self._rows = rows

    # Get the map lines, used to draw the map
    @property
    def rows(self) -> list[str]:
        return self._rows

    # Check if a robot can stand here
    def is_walkable(self, position: Position) -> bool:
        return self._is_inside(position) and self._cell(position) != BLOCKED

    # Where the robot can move
    def neighbours(self, position: Position) -> list[Position]:
        x, y = position.x, position.y
        around = [
            Position(x, y - 1),  # up
            Position(x, y + 1),  # down
            Position(x - 1, y),  # left
            Position(x + 1, y),  # right
        ]

        walkable = []
        for cell in around:
            if self.is_walkable(cell):
                walkable.append(cell)
        return walkable

    # Find all chargers on the map
    @property
    def chargers(self) -> list[Position]:
        found = []
        for y, row in enumerate(self._rows):
            for x, cell in enumerate(row):
                if cell == CHARGER:
                    found.append(Position(x, y))
        return found

    # Check if the position is within the map borders
    def _is_inside(self, position: Position) -> bool:
        if position.y < 0 or position.y >= len(self._rows):
            return False
        row = self._rows[position.y]
        return 0 <= position.x < len(row)

    # Get the character at this position
    def _cell(self, position: Position) -> str:
        return self._rows[position.y][position.x]
