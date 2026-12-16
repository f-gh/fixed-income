import numpy as np
from numpy import linalg as LA

# General implementation of pca


def fit_pca(X, n_components=3):

    # Center the data
    X_centered = X - X.mean(axis=0)

    # Calculate the covariance matrix
    C = 1 / (X_centered.shape[0] - 1) * np.matmul(np.transpose(X_centered), X_centered)

    # Calculate eigenvalues and eigenvectors
    eigenvalues, eigenvectors = LA.eigh(C)

    # Sort eigenvalues and eigenvectors from largers to smallest
    idx = np.argsort(eigenvalues)[::-1]
    eigenvalues = eigenvalues[idx]
    eigenvectors = eigenvectors[:, idx]

    # Explained variance ratio
    EVR = eigenvalues / np.sum(eigenvalues)

    return (
        eigenvalues[0:n_components],
        eigenvectors[:, 0:n_components],
        EVR[0:n_components],
    )


# Sign conventions allow the principal components to be interpreted consistently
# in the context of yield curve movements (level, slope, and curvature).
# Numpy returns normalized vectors but does not guarantee a sign convention.


def apply_yield_curve_sign_conventions(eigenvectors):
    eigenvectors = eigenvectors.copy()

    # At least three components are required
    if eigenvectors.shape[1] < 3:
        raise ValueError("At least three components are required")

    # At least four maturities are required
    if eigenvectors.shape[0] < 4:
        raise ValueError("At least four maturities are required")

    n_maturities = eigenvectors.shape[0]

    # If the average of first component (level) is negative,
    # flip the sign of component
    if eigenvectors[:, 0].mean() < 0:
        eigenvectors[:, 0] *= -1

    # If the second component (slope) is negative for the longest yield,
    # flip the sign of entire component
    if eigenvectors[-1, 1] < 0:
        eigenvectors[:, 1] *= -1

    # If the third component (curvature) is negative for the medium yields,
    # flip the sign of entire component
    start = round(n_maturities / 4)
    end = round(3 * n_maturities / 4)
    if eigenvectors[start:end, 2].mean() < 0:
        eigenvectors[:, 2] *= -1

    return eigenvectors
