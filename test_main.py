import pytest
from main import segment_distance, path_length, nearest


def test_segment_distance_zero():
    assert segment_distance(0, 0, 0, 0) == 0


def test_segment_distance_3_4_5():
    assert segment_distance(0, 0, 3, 4) == 5


def test_path_length_too_short():
    assert path_length([]) == 0.0
    assert path_length([(0, 0)]) == 0.0


def test_path_length_polyline():
    assert path_length([(0, 0), (3, 4), (3, 4)]) == 5


def test_nearest_ok():
    assert nearest((0, 0), [(5, 0), (1, 0), (2, 2)]) == (1, 0)


def test_nearest_empty():
    with pytest.raises(ValueError):
        nearest((0, 0), [])