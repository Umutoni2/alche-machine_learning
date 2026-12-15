#!/usr/bin/env python3
"""Calculates the mean and covariance of a data set."""

import numpy as np


def mean_cov(X):
    """Calculates the mean and covariance matrix of a data set.

    Args:
        X: A numpy.ndarray of shape (n, d) containing the data set.

    Returns:
        The mean with shape (1, d) and covariance with shape (d, d).
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        raise TypeError("X must be a 2D numpy.ndarray")
    if X.shape[0] < 2:
        raise ValueError("X must contain multiple data points")

    n = X.shape[0]
    mean = np.mean(X, axis=0, keepdims=True)
    centered = X - mean
    cov = np.dot(centered.T, centered) / (n - 1)
    return mean, cov
