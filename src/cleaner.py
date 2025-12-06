from __future__ import annotations

import re
from typing import Iterable, Optional, Tuple

import pandas as pd


def _to_snake(name: str) -> str:
    """
    Convert a string like 'Trip Start Time' to 'trip_start_time'.
    """
    name = name.strip()
    # Replace non-alphanumeric sequences with underscore
    name = re.sub(r"[^0-9a-zA-Z]+", "_", name)
    # Lowercase
    return name.lower().strip("_")


def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """
    Return a copy of df with snake_case column names.

    Example:
    'Trip Start Time' -> 'trip_start_time'
    """
    new_df = df.copy()
    new_df.columns = [_to_snake(c) for c in new_df.columns]
    return new_df


def _detect_time_columns(
    columns: Iterable[str],
) -> Tuple[Optional[str], Optional[str]]:
    """
    Heuristic to detect start and end timestamp columns.
    Works with typical Bike Share Toronto schemas.
    """
    cols = list(columns)

    # explicit common names first
    start_candidates = [
        "trip_start_time",
        "start_time",
        "start_datetime",
        "trip_start_datetime",
    ]
    end_candidates = [
        "trip_end_time",
        "end_time",
        "end_datetime",
        "trip_end_datetime",
    ]

    start = next((c for c in start_candidates if c in cols), None)
    end = next((c for c in end_candidates if c in cols), None)

    # fallback: pattern search
    if start is None:
        for c in cols:
            if "start" in c and "time" in c:
                start = c
                break

    if end is None:
        for c in cols:
            if "end" in c and "time" in c:
                end = c
                break

    return start, end


def convert_timestamps(
    df: pd.DataFrame,
    start_col: Optional[str] = None,
    end_col: Optional[str] = None,
) -> pd.DataFrame:
    """
    Convert trip start/end time columns to pandas datetime.

    Parameters
    ----------
    df : pd.DataFrame
        Input dataframe with raw text timestamps.
    start_col : str, optional
        Column name for trip start time. If None, it is auto-detected.
    end_col : str, optional
        Column name for trip end time. If None, it is auto-detected.

    Returns
    -------
    pd.DataFrame
        Copy of df with datetime columns.

    Raises
    ------
    KeyError
        If required timestamp columns cannot be found.
    """
    new_df = df.copy()

    if start_col is None or end_col is None:
        auto_start, auto_end = _detect_time_columns(new_df.columns)
        start_col = start_col or auto_start
        end_col = end_col or auto_end

    if start_col is None or end_col is None:
        raise KeyError(
            "Could not detect start/end timestamp columns. "
            "Pass them explicitly to convert_timestamps()."
        )

    new_df[start_col] = pd.to_datetime(new_df[start_col], errors="coerce")
    new_df[end_col] = pd.to_datetime(new_df[end_col], errors="coerce")

    # Optionally drop rows with invalid timestamps
    new_df = new_df.dropna(subset=[start_col, end_col])

    # Create convenience duration column in minutes if not present
    if "trip_duration_min" not in new_df.columns:
        duration = (new_df[end_col] - new_df[start_col]).dt.total_seconds() / 60.0
        new_df["trip_duration_min"] = duration

    return new_df
