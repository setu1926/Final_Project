from pathlib import Path
from typing import Union

import pandas as pd


def load_data(path: Union[str, Path]) -> pd.DataFrame:
    """
    Load the Bike Share Toronto ridership dataset from CSV.

    Parameters
    ----------
    path : str or Path
        Path to the CSV file.

    Returns
    -------
    pd.DataFrame
        Loaded dataframe.

    Raises
    ------
    FileNotFoundError
        If the file does not exist.
    ValueError
        If the CSV cannot be parsed.
    """
    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(f"Data file not found at: {path}")

    try:
        df = pd.read_csv(path)
    except Exception as exc:  # pragma: no cover - defensive
        raise ValueError(f"Could not read CSV file: {exc}") from exc

    if df.empty:
        raise ValueError("Loaded dataframe is empty")

    return df
