#!/usr/bin/env python3
"""Defines a binomial probability distribution."""


class Binomial:
    """Represents a binomial probability distribution."""

    def __init__(self, data=None, n=1, p=0.5):
        """Initializes the distribution from data or given parameters."""
        if data is None:
            if n <= 0:
                raise ValueError("n must be a positive value")
            if not 0 < p < 1:
                raise ValueError("p must be greater than 0 and less than 1")
            self.n = int(n)
            self.p = float(p)
        else:
            if not isinstance(data, list):
                raise TypeError("data must be a list")
            if len(data) < 2:
                raise ValueError("data must contain multiple values")
            mean = float(sum(data) / len(data))
            summation = 0
            for value in data:
                summation += (value - mean) ** 2
            variance = summation / len(data)
            self.p = 1 - (variance / mean)
            self.n = round(mean / self.p)
            self.p = float(mean / self.n)

    def pmf(self, k):
        """Calculates the probability mass at a given integer value."""
        if not isinstance(k, int):
            k = int(k)
        if k < 0 or k > self.n:
            return 0
        factorial_n = 1
        factorial_k = 1
        factorial_nk = 1
        for value in range(1, self.n + 1):
            factorial_n *= value
        for value in range(1, k + 1):
            factorial_k *= value
        for value in range(1, self.n - k + 1):
            factorial_nk *= value
        return (factorial_n / (factorial_k * factorial_nk) *
                self.p ** k * (1 - self.p) ** (self.n - k))

    def cdf(self, k):
        """Calculates the cumulative probability up to a given value."""
        if not isinstance(k, int):
            k = int(k)
        if k < 0 or k > self.n:
            return 0
        summation = 0
        for value in range(k + 1):
            summation += self.pmf(value)
        return summation
