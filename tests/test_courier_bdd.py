from pytest_bdd import scenarios, given, when, then, parsers
from main import segment_distance, path_length, nearest

scenarios("../features/courier.feature")


@when(
    parsers.parse("считаю расстояние сегмента от {x1:g} {y1:g} до {x2:g} {y2:g}"),
    target_fixture="distance",
)
def calc_segment(x1, y1, x2, y2):
    return segment_distance(x1, y1, x2, y2)


@then(parsers.parse("расстояние равно {value:g}"))
def check_distance(distance, value):
    assert distance == value


@when(
    parsers.parse("считаю длину пути по точкам {x1:g} {y1:g} и {x2:g} {y2:g} и {x3:g} {y3:g}"),
    target_fixture="length",
)
def calc_path(x1, y1, x2, y2, x3, y3):
    return path_length([(x1, y1), (x2, y2), (x3, y3)])


@then(parsers.parse("длина пути равна {value:g}"))
def check_length(length, value):
    assert length == value


@given(parsers.parse("точка старта {x:g} {y:g}"), target_fixture="origin")
def set_origin(x, y):
    return (x, y)


@given(
    parsers.parse("кандидаты {x1:g} {y1:g} и {x2:g} {y2:g} и {x3:g} {y3:g}"),
    target_fixture="candidates",
)
def set_candidates(x1, y1, x2, y2, x3, y3):
    return [(x1, y1), (x2, y2), (x3, y3)]


@when("ищу ближайшую точку", target_fixture="nearest_point")
def find_nearest(origin, candidates):
    return nearest(origin, candidates)


@then(parsers.parse("ближайшая точка {x:g} {y:g}"))
def check_nearest(nearest_point, x, y):
    assert nearest_point == (x, y)