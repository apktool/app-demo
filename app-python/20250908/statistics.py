from dataclasses import dataclass, asdict
from typing import Self

import numpy as np


@dataclass
class Statistics(object):
    p50: float = 0.00
    p90: float = 0.00
    p95: float = 0.00
    p99: float = 0.00
    avg: float = 0.00
    min: float = 0.00
    max: float = 0.00

    def to_dict(self):
        return asdict(self)

    @classmethod
    def to_class(cls, content: dict[str, float]) -> Self:
        return Statistics(**content)


def statistic(points: list[float]) -> Statistics:
    if len(points) == 0:
        return Statistics()

    arr = np.array(points)
    return Statistics(
        p50=round(np.percentile(arr, 50), 2),
        p90=round(np.percentile(arr, 90), 2),
        p95=round(np.percentile(arr, 95), 2),
        p99=round(np.percentile(arr, 99), 2),
        avg=round(np.mean(arr), 2),
        min=round(np.min(arr), 2),
        max=round(np.max(arr), 2),
    )
