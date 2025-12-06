"""
Toronto Bike-Sharing Analytics Tool

This package contains reusable modules for:
- loading and cleaning the Bike Share Toronto dataset
- computing analytics
- generating visualization figures for the dashboard
"""
from .loader import load_data
from .cleaner import clean_column_names, convert_timestamps
from .analytics import (
    compute_peak_hours,
    compute_busiest_stations,
    compute_average_trip_duration,
    compute_monthly_usage,
)
from .visualizations import (
    plot_hourly_usage,
    plot_monthly_usage,
    plot_station_usage,
)
