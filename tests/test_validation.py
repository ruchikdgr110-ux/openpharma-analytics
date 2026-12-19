import pytest

from openpharma.validation import percent_recovery, precision_summary


def test_percent_recovery():
    assert percent_recovery(9.8, 10.0) == pytest.approx(98.0)


def test_percent_recovery_rejects_zero_expected():
    with pytest.raises(ValueError):
        percent_recovery(1.0, 0.0)


def test_precision_summary():
    result = precision_summary([10.1, 9.9, 10.0, 10.2, 9.8])
    assert result["mean"] == pytest.approx(10.0)
    assert result["sample_sd"] == pytest.approx(0.158113883, rel=1e-6)
    assert result["rsd_percent"] == pytest.approx(1.58113883, rel=1e-6)


def test_precision_requires_two_values():
    with pytest.raises(ValueError):
        precision_summary([10.0])
