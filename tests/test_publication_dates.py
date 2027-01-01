import pandas as pd
import pytest
from publish_results import load_study
from test_publication import sample_study

@pytest.mark.parametrize('value',['not-a-date',''])
def test_invalid_daily_dates_have_clear_validation_errors(tmp_path,value):
    folder=sample_study(tmp_path)
    frame=pd.read_csv(folder/'net.csv',index_col=0)
    labels=frame.index.tolist();labels[0]=value;frame.index=labels
    frame.to_csv(folder/'net.csv')
    with pytest.raises(ValueError,match='valid daily return dates'):
        load_study(folder)


def test_distinct_times_on_one_day_are_not_separate_daily_sessions(tmp_path):
    folder = sample_study(tmp_path)
    path = folder / "net.csv"
    frame = pd.read_csv(path, index_col=0, parse_dates=True)
    dates = list(frame.index + pd.Timedelta(hours=16))
    dates[0] = dates[1] - pd.Timedelta(hours=6)
    frame.index = dates
    frame.to_csv(path)
    with pytest.raises(ValueError, match="dates must be unique and ordered"):
        load_study(folder)
