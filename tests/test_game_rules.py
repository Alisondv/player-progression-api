from game_rules import calculate_level


def test_0_xp_returns_level_1():
    assert calculate_level(0) == 1


def test_99_xp_returns_level_1():
    assert calculate_level(99) == 1


def test_100_xp_returns_level_2():
    assert calculate_level(100) == 2


def test_250_xp_returns_level_3():
    assert calculate_level(250) == 3


