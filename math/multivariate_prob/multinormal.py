#!/usr/bin/env python3
"""Defines a multivariate normal distribution."""

import numpy as np


class MultiNormal:
    """Represents a multivariate normal distribution."""

    def __init__(self, data):
        """Initializes the distribution from a data set.

        Args:
            data: A numpy.ndarray of shape (d, n) containing the data set.
        """
        if not isinstance(data, np.ndarray) or data.ndim != 2:
            raise TypeError("data must be a 2D numpy.ndarray")
        if data.shape[1] < 2:
            raise ValueError("data must contain multiple data points")

        self.mean = np.mean(data, axis=1, keepdims=True)
        centered = data - self.mean
        self.cov = np.dot(centered, centered.T) / (data.shape[1] - 1)

    def pdf(self, x):
        """Calculates the probability density at a data point.

        Args:
            x: A numpy.ndarray of shape (d, 1) containing a data point.

        Returns:
            The probability density at x.
        """
        if not isinstance(x, np.ndarray):
            raise TypeError("x must be a numpy.ndarray")

        d = self.mean.shape[0]
        if x.shape != (d, 1):
            raise ValueError("x must have the shape ({}, 1)".format(d))

        diff = x - self.mean
        det = np.linalg.det(self.cov)
        inv = np.linalg.inv(self.cov)
        norm = 1 / np.sqrt(((2 * np.pi) ** d) * det)
        exponent = np.matmul(np.matmul(diff.T, inv), diff)
        return (norm * np.exp(-0.5 * exponent))[0, 0]
