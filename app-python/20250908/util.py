import os
from typing import Callable, Awaitable


def get_files(directory: str, filterx: Callable[[str], bool]) -> list[str]:
    res = []
    for root, dirs, files in os.walk(directory):
        for file in files:
            if filterx(file):
                res.append(os.path.join(root, file))

    return res
