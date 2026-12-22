import pandas as pd
import pytest

from publish_results import load_study
from test_publication import sample_study


@pytest.mark.parametrize("filename, field", [
    ("performance.csv", "CAGR"),
    ("net.csv", "SPY buy & hold"),
])
def test_conflicting_duplicate_columns_are_rejected(tmp_path, filename, field):
    folder = sample_study(tmp_path)
    path = folder / filename
    frame = pd.read_csv(path, index_col=0)
    frame.insert(len(frame.columns), field, 0.0, allow_duplicates=True)
    frame.to_csv(path)
    with pytest.raises(ValueError, match="duplicate column") as error:
        load_study(folder)
    assert filename in str(error.value)
    assert field in str(error.value)
