"""Accuracy and precision calculations."""

from __future__ import annotations

import math
from statistics import mean, stdev
from typing import Iterable


def percent_recovery(measured: float, expected: float) -> float:
    """Return percentage recovery: measured / expected * 100.

    `measured` and `expected` must use the same units. `expected` must be > 0.
    """
    if not math.isfinite(measured) or not math.isfinite(expected):
        raise ValueError("Inputs must be finite numbers.")
    if expected <= 0:
        raise ValueError("Expected amount must be greater than zero.")
    return (measured / expected) * 100.0


def precision_summary(values: Iterable[float]) -> dict[str, float]:
    """Summarise replicate measurements using sample SD and %RSD.

    At least two finite measurements are required. %RSD is undefined when
    the mean is zero, so a zero mean raises ValueError.
    """
    data = [float(value) for value in values]
    if len(data) < 2:
        raise ValueError("At least two replicate measurements are required.")
    if not all(math.isfinite(value) for value in data):
        raise ValueError("All measurements must be finite numbers.")

    average = mean(data)
    if average == 0:
        raise ValueError("%RSD is undefined when the mean is zero.")

    standard_deviation = stdev(data)  # sample standard deviation, n - 1
    rsd = (standard_deviation / abs(average)) * 100.0

    return {
        "n": float(len(data)),
        "mean": average,
        "sample_sd": standard_deviation,
        "rsd_percent": rsd,
    }
