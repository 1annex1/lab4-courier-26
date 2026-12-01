import math
from typing import List, Tuple


def segment_distance(x1: float, y1: float, x2: float, y2: float) -> float:
    """Евклидово расстояние."""
    return math.hypot(x2 - x1, y2 - y1)


def path_length(points: List[Tuple[float, float]]) -> float:
    """Сумма сегментов; меньше 2 точек — 0.0."""
    if len(points) < 2:
        return 0.0
    total = 0.0
    for i in range(1, len(points)):
        x1, y1 = points[i - 1]
        x2, y2 = points[i]
        total += segment_distance(x1, y1, x2, y2)
    return total


def nearest(
    origin: Tuple[float, float],
    candidates: List[Tuple[float, float]],
) -> Tuple[float, float]:
    """Ближайшая точка; пустой candidates — ValueError."""
    if not candidates:
        raise ValueError("candidates must not be empty")
    ox, oy = origin
    return min(candidates, key=lambda p: segment_distance(ox, oy, p[0], p[1]))