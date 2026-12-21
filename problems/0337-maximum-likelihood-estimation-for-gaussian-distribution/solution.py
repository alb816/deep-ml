import numpy as np

def gaussian_mle(data: np.ndarray) -> tuple:
    """
    Compute Maximum Likelihood Estimates for Gaussian distribution parameters.
    
    Args:
        data: 1D numpy array of observations
        
    Returns:
        Tuple of (mean_mle, variance_mle)
    """
    n = data.size

    mean_mle = np.sum(data) / n
    var_mle = np.sum((data - mean_mle) ** 2) / n
    
    return mean_mle, var_mle