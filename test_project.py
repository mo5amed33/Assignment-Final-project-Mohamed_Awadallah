import pytest
from project import clean_missing_values, normalize_column, detect_outliers


def test_clean_missing_values():
    sample = [
        {"age": "20", "score": "80"},
        {"age": "", "score": "90"},
        {"age": "40", "score": "NaN"},
    ]
    cleaned_mean = clean_missing_values(sample, strategy="mean")
    assert len(cleaned_mean) == 3
    assert cleaned_mean[1]["age"] == "30.0000"
    assert cleaned_mean[2]["score"] == "85.0000"

    cleaned_drop = clean_missing_values(sample, strategy="drop")
    assert len(cleaned_drop) == 1
    assert cleaned_drop[0] == {"age": "20", "score": "80"}

    with pytest.raises(ValueError):
        clean_missing_values(sample, strategy="median")


def test_normalize_column():
    assert normalize_column([10.0, 20.0, 30.0]) == [0.0, 0.5, 1.0]
    assert normalize_column([5.0, 5.0, 5.0]) == [0.0, 0.0, 0.0]
    assert normalize_column([]) == []


def test_detect_outliers():
    data = [10.0, 11.0, 10.5, 11.5, 10.2, 100.0]
    assert detect_outliers(data, threshold=2.0) == [100.0]
    assert detect_outliers([1.0, 2.0, 3.0], threshold=2.0) == []
    assert detect_outliers([5.0], threshold=2.0) == []

    with pytest.raises(ValueError):
        detect_outliers(data, threshold=0)
