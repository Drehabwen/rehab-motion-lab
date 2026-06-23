from __future__ import annotations

import math
from typing import Sequence

Point = Sequence[float]


def _vector(start: Point, end: Point) -> list[float]:
    if len(start) != len(end):
        raise ValueError("Points must have the same dimensionality.")
    return [float(e) - float(s) for s, e in zip(start, end)]


def angle_degrees(a: Point, b: Point, c: Point) -> float:
    """Return the angle ABC in degrees for 2D or 3D landmarks."""
    ba = _vector(b, a)
    bc = _vector(b, c)
    dot = sum(x * y for x, y in zip(ba, bc))
    norm_ba = math.sqrt(sum(x * x for x in ba))
    norm_bc = math.sqrt(sum(x * x for x in bc))
    if norm_ba == 0 or norm_bc == 0:
        raise ValueError("Cannot compute an angle with overlapping points.")
    cosine = max(-1.0, min(1.0, dot / (norm_ba * norm_bc)))
    return math.degrees(math.acos(cosine))


def normalized_symmetry_index(left: float, right: float, eps: float = 1e-9) -> float:
    """Return absolute left-right asymmetry as a percentage of their mean."""
    denominator = (abs(left) + abs(right)) / 2.0
    return abs(left - right) / max(denominator, eps) * 100.0


def classify_symmetry_risk(index: float) -> str:
    """Map a symmetry index into simple screening bands."""
    if index < 5:
        return "low"
    if index < 12:
        return "watch"
    if index < 20:
        return "elevated"
    return "high"


def squat_depth_ratio(hip_y: float, knee_y: float, ankle_y: float) -> float:
    """Estimate squat depth in image coordinates where y increases downward.

    A value near 0 means the hip is near knee height. Positive values indicate
    the hip is lower than the knee; negative values indicate it is higher.
    """
    leg_span = max(abs(ankle_y - knee_y), 1e-9)
    return (hip_y - knee_y) / leg_span
