#!/usr/bin/env python3
"""Calculates correlation matrices from covariance matrices."""

import numpy as np


def correlation(C):
    """Calculates a correlation matrix from a covariance matrix.

    Args:
        C: A numpy.ndarray of shape (d, d) containing the covariance matrix.

    Returns:
        A numpy.ndarray of shape (d, d) containing the correlation matrix.
    """
    if not isinstance(C, np.ndarray):
        raise TypeError("C must be a numpy.ndarray")
    if C.ndim != 2 or C.shape[0] != C.shape[1]:
        raise ValueError("C must be a 2D square matrix")

    d = C.shape[0]
    corr_matrix = np.zeros_like(C, dtype=float)
    stddev = np.sqrt(np.diag(C))

    for i in range(d):
        for j in range(d):
            if stddev[i] != 0 and stddev[j] != 0:
                corr_matrix[i, j] = C[i, j] / (stddev[i] * stddev[j])
            elif stddev[i] == 0 and stddev[j] == 0:
                corr_matrix[i, j] = 0
            else:
                corr_matrix[i, j] = np.nan
    return corr_matrix
