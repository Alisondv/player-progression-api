import pytest

from app.game_rules import add_experience, calculate_level


def test_0_xp_returns_level_1():
    assert calculate_level(0) == 1


def test_99_xp_returns_level_1():
    assert calculate_level(99) == 1


def test_100_xp_returns_level_2():
    assert calculate_level(100) == 2


def test_250_xp_returns_level_3():
    assert calculate_level(250) == 3

    
def test_adding_50_xp_to_0_returns_50():
    assert add_experience(0, 50) == 50


def test_adding_30_xp_to_80_returns_110():
    assert add_experience(80, 30) == 110


def test_adding_0_xp_raises_value_error():
    with pytest.raises(ValueError):
        add_experience(100, 0)


def test_adding_negative_xp_raises_value_error():
    with pytest.raises(ValueError):
        add_experience(100, -50)