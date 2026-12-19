import pytest

from openpharma.calibration import fit_calibration, estimate_lod_loq


def test_calibration_fit_and_prediction():
    model = fit_calibration([1, 2, 3], [3, 5, 7])
    assert model.slope == pytest.approx(2.0)
    assert model.intercept == pytest.approx(1.0)
    assert model.r_squared == pytest.approx(1.0)
    assert model.predict_response(4) == pytest.approx(9.0)
    assert model.back_calculate_concentration(9) == pytest.approx(4.0)


def test_lod_loq():
    lod, loq = estimate_lod_loq(sigma=2.0, slope=4.0)
    assert lod == pytest.approx(1.65)
    assert loq == pytest.approx(5.0)


def test_calibration_requires_paired_data():
    with pytest.raises(ValueError):
        fit_calibration([1, 2, 3], [2, 4])


def test_lod_requires_positive_sigma():
    with pytest.raises(ValueError):
        estimate_lod_loq(sigma=0, slope=2)
