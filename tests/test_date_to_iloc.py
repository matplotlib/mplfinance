import pandas as pd
import pytest

from mplfinance._utils import _date_to_iloc


@pytest.mark.parametrize("date", ["2025-01-01", "2025-01-05"])
def test_line_date_outside_index(date):
    dates = pd.date_range("2025-01-02", periods=3).to_series()
    with pytest.raises(ValueError, match="range of plotted data") as exc:
        _date_to_iloc(dates, pd.Timestamp(date))
    assert "2025-01-02" in str(exc.value)
    assert "2025-01-04" in str(exc.value)
