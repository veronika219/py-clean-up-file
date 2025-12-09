import os
from pathlib import Path


class CleanUpFile:
    def __init__(self, filename: str) -> None:
        self.filename = filename

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, exc_traceback):
        if Path(self.filename).exists():
            os.remove(self.filename)
