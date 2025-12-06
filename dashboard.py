"""
Streamlit dashboard for the Toronto Bike-Sharing Analytics Tool.
"""

from pathlib import Path

import pandas as pd
import streamlit as st

from src.cleaner import clean_column_names, convert_timestamps
from src.loader import load_data
from src.analytics import (
    compute_peak_hours,
    compute_busiest_stations,
    compute_average_trip_duration,
    compute_monthly_usage,
)
from src.visualizations import (
    plot_hourly_usage,
    plot_monthly_usage,
    plot_station_usage,
)

DATA_PATH = Path("data/bike_share_ridership_2024_08.csv")


@st.cache_data
def load_and_prepare(path: Path) -> pd.DataFrame:
    df = load_data(path)
    df = clean_column_names(df)
    df = convert_timestamps(df)
    return df


def main():
    st.title("Toronto Bike-Sharing Analytics Tool 🚲")

    st.sidebar.header("Controls")

    if not DATA_PATH.exists():
        st.error(f"Data file not found at {DATA_PATH}. Please check the path.")
        return

    df = load_and_prepare(DATA_PATH)

    # Sidebar filters
    # Assume column 'trip_start_time' exists after cleaning
    min_date = df["trip_start_time"].min().date()
    max_date = df["trip_start_time"].max().date()

    date_range = st.sidebar.date_input(
        "Filter by date range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date,
    )

    if isinstance(date_range, tuple) and len(date_range) == 2:
        start_date, end_date = date_range
        mask = (df["trip_start_time"].dt.date >= start_date) & (
            df["trip_start_time"].dt.date <= end_date
        )
        df = df.loc[mask]

    # Optional station filter if columns exist
    station_col = None
    for col in ("start_station_name", "from_station_name"):
        if col in df.columns:
            station_col = col
            break

    if station_col:
        stations = sorted(df[station_col].dropna().unique().tolist())
        selected_station = st.sidebar.selectbox(
            "Filter by start station (optional)", ["All"] + stations
        )
        if selected_station != "All":
            df = df[df[station_col] == selected_station]

    st.markdown("### Overview Metrics")

    trip_count = len(df)
    avg_duration = compute_average_trip_duration(df)
    st.metric("Total Trips", f"{trip_count:,}")
    st.metric("Average Trip Duration (min)", f"{avg_duration['mean']:.1f}")

    st.markdown("---")

    st.subheader("Peak Usage Hours")
    peak_hours = compute_peak_hours(df)
    fig_hours = plot_hourly_usage(peak_hours)
    st.pyplot(fig_hours)

    st.subheader("Top Stations (Start + End)")
    busiest = compute_busiest_stations(
        df,
        start_station_col=station_col or "start_station_name",
        end_station_col="end_station_name"
        if "end_station_name" in df.columns
        else station_col or "start_station_name",
    )
    st.dataframe(busiest)
    fig_stations = plot_station_usage(busiest)
    st.pyplot(fig_stations)

    st.subheader("Monthly Usage Trend")
    monthly = compute_monthly_usage(df)
    fig_monthly = plot_monthly_usage(monthly)
    st.pyplot(fig_monthly)

    st.markdown("Data preview")
    st.dataframe(df.head())


if __name__ == "__main__":
    main()
