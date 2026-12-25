from pathlib import Path

from fleet.domain.grid import Grid


# =========================
# FILE MAP REPOSITORY CLASS
# Reads the city map from a text file
# =========================
class FileMapRepository:
    def __init__(self, file_path: Path) -> None:
        self._file_path = file_path

    # Read the file and build the grid
    def load(self) -> Grid:
        text = self._file_path.read_text()
        rows = text.splitlines()
        return Grid(rows)
