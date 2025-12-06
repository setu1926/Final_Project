import pandas as pd
import pytest

from src.loader import load_data


def test_load_data_success(tmp_path):
    # Arrange
    df = pd.DataFrame({"a": [1, 2, 3]})
    csv_path = tmp_path / "test.csv"
    df.to_csv(csv_path, index=False)

    # Act
    loaded = load_data(csv_path)

    # Assert
    assert not loaded.empty
    assert list(loaded.columns) == ["a"]


def test_load_data_missing_file():
    with pytest.raises(FileNotFoundError):
        load_data("this_file_does_not_exist.csv")
