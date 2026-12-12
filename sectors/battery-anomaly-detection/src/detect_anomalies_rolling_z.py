"""Reusable rolling z-score anomaly detection for battery telemetry."""

from __future__ import annotations

import pandas as pd


def detect_anomalies_rolling_z(
    frame: pd.DataFrame,
    columns: list[str],
    window: int = 50,
    threshold: float = 3.0,
) -> pd.Series:
    """Return a boolean mask for rows anomalous in any selected numeric column."""
    if window < 2:
        raise ValueError("window must be at least 2")
    if threshold <= 0:
        raise ValueError("threshold must be positive")

    flags = pd.DataFrame(index=frame.index)
    for column in columns:
        if column not in frame or not pd.api.types.is_numeric_dtype(frame[column]):
            continue
        rolling = frame[column].rolling(window=window, center=True, min_periods=window // 2)
        score = (frame[column] - rolling.mean()) / rolling.std().replace(0, pd.NA)
        flags[column] = score.abs().gt(threshold).fillna(False)

    if flags.empty:
        return pd.Series(False, index=frame.index, dtype=bool)
    return flags.any(axis=1)
