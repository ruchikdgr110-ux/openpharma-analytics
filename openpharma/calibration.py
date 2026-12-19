"""Calibration regression and estimated LOD/LOQ calculations."""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class CalibrationResult:
    """Results from unweighted ordinary least-squares linear regression."""

    slope: float
    intercept: float
    r_squared: float
    x_values: tuple[float, ...]
    y_values: tuple[float, ...]

    def predict_response(self, concentration: float) -> float:
        """Calculate response predicted by the fitted calibration line."""
        return self.intercept + self.slope * concentration

    def back_calculate_concentration(self, response: float) -> float:
        """Calculate concentration from response using the fitted line."""
        if self.slope == 0:
            raise ValueError("Cannot back-calculate with a zero slope.")
        return (response - self.intercept) / self.slope

    @property
    def residuals(self) -> tuple[float, ...]:
        """Observed response minus fitted response for each calibration point."""
        return tuple(
            observed - self.predict_response(concentration)
            for concentration, observed in zip(self.x_values, self.y_values)
        )


def fit_calibration(
    concentrations: Iterable[float], responses: Iterable[float]
) -> CalibrationResult:
    """Fit response = intercept + slope * concentration by ordinary least squares.

    Requires at least three paired, finite observations and at least two
    distinct concentration values. This is unweighted linear regression.
    """
    x = tuple(float(value) for value in concentrations)
    y = tuple(float(value) for value in responses)

    if len(x) != len(y):
        raise ValueError("Concentrations and responses must have equal lengths.")
    if len(x) < 3:
        raise ValueError("At least three calibration points are required.")
    if not all(math.isfinite(value) for value in (*x, *y)):
        raise ValueError("All calibration values must be finite numbers.")

    x_mean = sum(x) / len(x)
    y_mean = sum(y) / len(y)
    ss_xx = sum((value - x_mean) ** 2 for value in x)
    ss_yy = sum((value - y_mean) ** 2 for value in y)
    ss_xy = sum((a - x_mean) * (b - y_mean) for a, b in zip(x, y))

    if ss_xx == 0:
        raise ValueError("Calibration concentrations must not all be identical.")
    if ss_yy == 0:
        raise ValueError("Responses have no variation; R-squared is undefined.")

    slope = ss_xy / ss_xx
    intercept = y_mean - slope * x_mean
    r_squared = (ss_xy ** 2) / (ss_xx * ss_yy)

    return CalibrationResult(
        slope=slope,
        intercept=intercept,
        r_squared=r_squared,
        x_values=x,
        y_values=y,
    )


def estimate_lod_loq(sigma: float, slope: float) -> tuple[float, float]:
    """Estimate LOD and LOQ using 3.3*sigma/slope and 10*sigma/slope.

    `sigma` is a justified standard deviation of response and `slope` is the
    calibration slope. Both must be positive and use compatible units.
    These are estimates; the selected sigma source and results require
    scientific justification and experimental verification.
    """
    if not math.isfinite(sigma) or not math.isfinite(slope):
        raise ValueError("Sigma and slope must be finite numbers.")
    if sigma <= 0:
        raise ValueError("Sigma must be greater than zero.")
    if slope == 0:
        raise ValueError("Slope must not be zero.")

    absolute_slope = abs(slope)
    lod = 3.3 * sigma / absolute_slope
    loq = 10.0 * sigma / absolute_slope
    return lod, loq
