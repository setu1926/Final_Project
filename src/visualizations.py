from __future__ import annotations

from typing import List, Tuple

import matplotlib.pyplot as plt
import pandas as pd


def plot_hourly_usage(hourly_data: List[Tuple[int, int]]):
    """
    Create a simple bar chart from (hour, count) tuples.
    Returns a matplotlib Figure.
    """
    hours = [h for h, _ in hourly_data]
    counts = [c for _, c in hourly_data]

    fig, ax = plt.subplots()
    ax.bar(hours, counts)
    ax.set_xlabel("Hour of Day")
    ax.set_ylabel("Number of Trips")
    ax.set_title("Peak Bike Usage by Hour")
    ax.set_xticks(range(0, 24, 1))
    return fig


def plot_monthly_usage(monthly_df: pd.DataFrame):
    """
    Plot trips per month from dataframe produced by compute_monthly_usage().
    """
    fig, ax = plt.subplots()
    ax.plot(monthly_df["month"], monthly_df["trips"], marker="o")
    ax.set_xlabel("Month")
    ax.set_ylabel("Number of Trips")
    ax.set_title("Monthly Bike Usage Trend")
    ax.tick_params(axis="x", rotation=45)
    fig.tight_layout()
    return fig


def plot_station_usage(stations_df: pd.DataFrame):
    """
    Plot top stations by trips from dataframe produced by compute_busiest_stations().
    """
    fig, ax = plt.subplots()
    ax.barh(stations_df["station_name"], stations_df["trips"])
    ax.set_xlabel("Number of Trips")
    ax.set_ylabel("Station")
    ax.set_title("Top Stations by Total Trips")
    ax.invert_yaxis()
    fig.tight_layout()
    return fig
