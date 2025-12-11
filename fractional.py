from __future__ import annotations
from math import gcd


class Fractional:
    def __init__(self, numerator: int, denominator: int):
        if denominator == 0:
            raise ValueError("Denominator can not be zero.")

        # Ensure denominator is always positive
        if denominator < 0:
            numerator = -numerator
            denominator = -denominator

        self.numerator = numerator
        self.denominator = denominator
        self._simplify()

    def __repr__(self):
        return f"Fractional({self.numerator}, {self.denominator})"

    def _simplify(self):
        """Simplify the fraction using the GCD."""
        g = gcd(self.numerator, self.denominator)
        self.numerator //= g
        self.denominator //= g

    # a/b + c/d = (ad + bc) / bd
    def __add__(self, other: Fractional) -> Fractional:
        if not isinstance(other, Fractional):
            return NotImplemented
        return Fractional(
            self.numerator * other.denominator + other.numerator * self.denominator,
            self.denominator * other.denominator,
        )

    # a/b - c/d = (ad - bc) / bd
    def __sub__(self, other: Fractional) -> Fractional:
        if not isinstance(other, Fractional):
            return NotImplemented
        return Fractional(
            self.numerator * other.denominator - other.numerator * self.denominator,
            self.denominator * other.denominator,
        )

    # (a/b)/(c/d) = ac/bd
    def __mul__(self, other: Fractional) -> Fractional:
        if not isinstance(other, Fractional):
            return NotImplemented
        return Fractional(
            self.numerator * other.numerator, self.denominator * other.denominator
        )

    # (a/b)/(c/d) = self.num/self.den * other
    def __truediv__(self, other: Fractional) -> Fractional:
        if not isinstance(other, Fractional):
            return NotImplemented
        return Fractional(
            self.numerator * other.denominator, self.denominator * other.numerator
        )

    # ==
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Fractional):
            return NotImplemented
        return self.numerator * other.denominator == other.numerator * self.denominator

    # <=
    def __le__(self, other: Fractional) -> bool:
        if not isinstance(other, Fractional):
            return NotImplemented
        return self.numerator * other.denominator <= self.denominator * other.numerator

    # >
    def __gt__(self, other: "Fractional") -> bool:
        if not isinstance(other, Fractional):
            return NotImplemented
        return self.numerator * other.denominator > self.denominator * other.numerator

    # <
    def __lt__(self, other: Fractional) -> bool:
        if not isinstance(other, Fractional):
            return NotImplemented
        return self.numerator * other.denominator < self.denominator * other.numerator

    # >=
    def __ge__(self, other: Fractional) -> bool:
        if not isinstance(other, Fractional):
            return NotImplemented
        return self.numerator * other.denominator >= self.denominator * other.numerator
