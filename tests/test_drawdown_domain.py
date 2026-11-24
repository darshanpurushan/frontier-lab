import pandas as pd
import pytest

from publish_results import load_study
from test_publication import sample_study


@pytest.mark.parametrize("value", [float("nan"), float("inf"), -float("inf"), .01, -1.01])
def test_impossible_drawdown_cannot_be_published(tmp_path, value):
    folder = sample_study(tmp_path)
    table = pd.read_csv(folder / "performance.csv", index_col=0)
    table.loc["Equal weight", "Max drawdown"] = value
    table.to_csv(folder / "performance.csv")
    with pytest.raises(ValueError, match="drawdown.*between -100% and 0%"):
        load_study(folder)


@pytest.mark.parametrize("value", [-1., 0.])
def test_drawdown_domain_includes_total_loss_and_no_drawdown(tmp_path, value):
    folder = sample_study(tmp_path)
    table = pd.read_csv(folder / "performance.csv", index_col=0)
    table.loc["Equal weight", "Max drawdown"] = value
    table.to_csv(folder / "performance.csv")
    _, result, _, _ = load_study(folder)
    assert result.loc["Equal weight", "Max drawdown"] == value
