import pandas as pd
import pytest

from src.cleaner import clean_column_names, convert_timestamps


def test_clean_column_names_snake_case():
    df = pd.DataFrame({"Trip Start Time": ["2024-01-01 10:00"]})
    cleaned = clean_column_names(df)
    assert "trip_start_time" in cleaned.columns
    assert "Trip Start Time" not in cleaned.columns


def test_convert_timestamps_auto_detect():
    df = pd.DataFrame(
        {
            "Trip Start Time": ["2024-01-01 10:00:00"],
            "Trip End Time": ["2024-01-01 10:20:00"],
        }
    )
    df = clean_column_names(df)
    converted = convert_timestamps(df)
    assert pd.api.types.is_datetime64_any_dtype(converted["trip_start_time"])
    assert pd.api.types.is_datetime64_any_dtype(converted["trip_end_time"])
    assert "trip_duration_min" in converted.columns
    assert converted["trip_duration_min"].iloc[0] == 20.0


def test_convert_timestamps_missing_columns_raises():
    df = pd.DataFrame({"something": [1]})
    with pytest.raises(KeyError):
        convert_timestamps(df)
