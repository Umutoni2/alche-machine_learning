#!/usr/bin/env python3
"""Defines a Poisson probability distribution."""


class Poisson:
    """Represents a Poisson probability distribution."""

    def __init__(self, data=None, lambtha=1.):
        """Initializes the distribution from data or a given rate."""
        if data is None:
            if lambtha <= 0:
                raise ValueError("lambtha must be a positive value")
            self.lambtha = float(lambtha)
        else:
            if not isinstance(data, list):
                raise TypeError("data must be a list")
            if len(data) < 2:
                raise ValueError("data must contain multiple values")
            self.lambtha = float(sum(data) / len(data))

    def pmf(self, k):
        """Calculates the probability mass at a given integer value."""
        if not isinstance(k, int):
            k = int(k)
        if k < 0:
            return 0
        e = 2.7182818285
        factorial = 1
        for value in range(1, k + 1):
            factorial *= value
        return (e ** (-self.lambtha) * self.lambtha ** k) / factorial

    def cdf(self, k):
        """Calculates the cumulative probability up to a given value."""
        if not isinstance(k, int):
            k = int(k)
        if k < 0:
            return 0
        e = 2.7182818285
        summation = 0
        for value in range(k + 1):
            factorial = 1
            for factor in range(1, value + 1):
                factorial *= factor
            summation += self.lambtha ** value / factorial
        return e ** (-self.lambtha) * summation
