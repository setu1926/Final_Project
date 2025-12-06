from __future__ import annotations

from typing import List, Tuple

import pandas as pd


def compute_peak_hours(
    df: pd.DataFrame,
    time_col: str = "trip_start_time",
    top_n: int = 3,
) -> List[Tuple[int, int]]:
    """
    Compute the top N peak hours by trip count.

    Returns a list of (hour, count) sorted by count descending.
    """
    if time_col not in df.columns:
        raise KeyError(f"{time_col} not found in dataframe.")

    if not pd.api.types.is_datetime64_any_dtype(df[time_col]):
        raise TypeError(f"{time_col} must be a datetime column.")

    hourly_counts = df[time_col].dt.hour.value_counts().sort_values(ascending=False)
    top = hourly_counts.head(top_n)
    return list(zip(top.index.tolist(), top.values.tolist()))


def compute_busiest_stations(
    df: pd.DataFrame,
    start_station_col: str = "start_station_name",
    end_station_col: str = "end_station_name",
    top_n: int = 5,
) -> pd.DataFrame:
    """
    Compute the top N busiest stations by total trips (start + end).

    Returns a dataframe with columns: station_name, trips.
    """
    for col in (start_station_col, end_station_col):
        if col not in df.columns:
            raise KeyError(f"{col} not found in dataframe.")

    start_counts = df[start_station_col].value_counts()
    end_counts = df[end_station_col].value_counts()
    total = start_counts.add(end_counts, fill_value=0).sort_values(ascending=False)

    result = total.head(top_n).reset_index()
    result.columns = ["station_name", "trips"]
    return result


def compute_average_trip_duration(
    df: pd.DataFrame,
    duration_col: str = "trip_duration_min",
) -> dict:
    """
    Compute mean and median trip duration (in minutes).

    Returns a small dict so it's easy to display and test.
    """
    if duration_col not in df.columns:
        raise KeyError(f"{duration_col} not found in dataframe.")

    series = df[duration_col].dropna()
    return {
        "mean": float(series.mean()),
        "median": float(series.median()),
        "min": float(series.min()),
        "max": float(series.max()),
    }


def compute_monthly_usage(
    df: pd.DataFrame,
    time_col: str = "trip_start_time",
) -> pd.DataFrame:
    """
    Compute monthly trip counts.

    Returns dataframe with columns:
    - month (string, e.g. '2024-08')
    - trips
    """
    if time_col not in df.columns:
        raise KeyError(f"{time_col} not found in dataframe.")

    if not pd.api.types.is_datetime64_any_dtype(df[time_col]):
        raise TypeError(f"{time_col} must be a datetime column.")

    monthly = (
        df.groupby(df[time_col].dt.to_period("M"))
        .size()
        .reset_index(name="trips")
    )
    monthly["month"] = monthly[time_col].astype(str)
    monthly = monthly[["month", "trips"]]
    return monthly
