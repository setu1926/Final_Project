import pandas as pd
import pytest

from src.analytics import compute_peak_hours


def _sample_df():
    return pd.DataFrame(
        {
            "trip_start_time": pd.to_datetime(
                [
                    "2024-01-01 08:05",
                    "2024-01-01 08:15",
                    "2024-01-01 09:10",
                    "2024-01-01 17:30",
                    "2024-01-01 17:45",
                    "2024-01-01 17:55",
                ]
            )
        }
    )


def test_compute_peak_hours_top_three():
    df = _sample_df()
    result = compute_peak_hours(df, top_n=2)
    # Expect 17:00 hour to be first because it occurs 3 times
    assert result[0][0] == 17
    assert result[0][1] == 3
    assert len(result) == 2


def test_compute_peak_hours_requires_datetime():
    df = pd.DataFrame({"trip_start_time": ["2024-01-01 10:00"]})
    with pytest.raises(TypeError):
        compute_peak_hours(df)
