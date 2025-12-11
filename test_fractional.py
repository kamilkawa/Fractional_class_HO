import pytest
from fractional import Fractional


def test_initialization_and_simplification():
    # Testing fractional class constructor
    f = Fractional(10, 20)
    assert f.numerator == 1
    assert f.denominator == 2

    # Testing negative sign handling, it's strange to write numbers like 1/-2 so I am handling it to be: -1/2
    f_neg = Fractional(1, -2)
    assert f_neg.numerator == -1
    assert f_neg.denominator == 2

    f_neg_both = Fractional(-1, -2)
    assert f_neg_both.numerator == 1
    assert f_neg_both.denominator == 2

    with pytest.raises(ValueError):
        Fractional(1, 0)


def test_str_repr():
    f = Fractional(1, 2)
    assert repr(f) == "Fractional(1, 2)"


def test_addition():
    f1 = Fractional(1, 2)
    f2 = Fractional(1, 3)
    # 1/2 + 1/3 = 5/6
    assert f1 + f2 == Fractional(5, 6)


def test_subtraction():
    f1 = Fractional(1, 2)
    f2 = Fractional(1, 3)
    # 1/2 - 1/3 = 1/6
    assert f1 - f2 == Fractional(1, 6)


def test_multiplication():
    f1 = Fractional(1, 2)
    f2 = Fractional(2, 3)
    # 1/2 * 2/3 = 1/3
    assert f1 * f2 == Fractional(1, 3)


def test_division():
    f1 = Fractional(1, 2)
    f2 = Fractional(1, 3)
    # (1/2) / (1/3) = 3/2
    assert f1 / f2 == Fractional(3, 2)


def test_comparisons():
    f_small = Fractional(1, 4)
    f_mid = Fractional(2, 4)
    f_big = Fractional(3, 4)

    assert f_mid == Fractional(1, 2)

    assert f_small < f_mid
    assert not (f_mid < f_small)

    assert f_small <= f_mid
    assert f_mid <= f_mid
    assert not (f_big <= f_mid)

    assert f_big > f_mid
    assert not (f_small > f_mid)

    assert f_big >= f_mid
    assert f_mid >= f_mid
    assert not (f_small >= f_mid)
