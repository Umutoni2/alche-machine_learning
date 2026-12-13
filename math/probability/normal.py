#!/usr/bin/env python3
"""Defines a normal probability distribution."""


class Normal:
    """Represents a normal probability distribution."""

    def __init__(self, data=None, mean=0., stddev=1.):
        """Initializes the distribution from data or supplied parameters."""
        if data is None:
            if stddev <= 0:
                raise ValueError("stddev must be a positive value")
            self.stddev = float(stddev)
            self.mean = float(mean)
        else:
            if not isinstance(data, list):
                raise TypeError("data must be a list")
            if len(data) < 2:
                raise ValueError("data must contain multiple values")
            self.mean = float(sum(data) / len(data))
            summation = 0
            for value in data:
                summation += (value - self.mean) ** 2
            self.stddev = (summation / len(data)) ** 0.5

    def z_score(self, x):
        """Calculates the z-score corresponding to a given x-value."""
        return (x - self.mean) / self.stddev

    def x_value(self, z):
        """Calculates the x-value corresponding to a given z-score."""
        return (z * self.stddev) + self.mean

    def pdf(self, x):
        """Calculates the probability density at a given x-value."""
        e = 2.7182818285
        pi = 3.1415926536
        return (1 / (self.stddev * (2 * pi) ** 0.5) *
                e ** (-0.5 * ((x - self.mean) / self.stddev) ** 2))

    def cdf(self, x):
        """Calculates the cumulative probability up to a given x-value."""
        pi = 3.1415926536
        value = (x - self.mean) / (self.stddev * (2 ** 0.5))
        result = value - (value ** 3 / 3) + (value ** 5 / 10)
        result -= (value ** 7 / 42) - (value ** 9 / 216)
        result *= 2 / (pi ** 0.5)
        return 0.5 * (1 + result)
