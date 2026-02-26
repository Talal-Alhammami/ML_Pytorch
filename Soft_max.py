#%%import numpy as np
import numpy as np

def softmax(x):
    """Compute the softmax of vector x.

    Args:
        x: A numpy array of shape (n,)

    Returns:
        A numpy array of shape (n,) representing the softmax of x.
    """
    # Subtract the max for numerical stability
    e_x = np.exp(x - np.max(x))
    return e_x / e_x.sum(axis=0)

def softmax(L):
    exp_L = np.exp(L)
    return list(np.divide(exp_L, exp_L.sum()))

import math
def softmax(L):
    exp_L = [math.e ** i for i in L]
    sum_exp_L = sum(exp_L)
    result = [i / sum_exp_L for i in exp_L]
    return result


# Example usage:
if __name__ == "__main__":
    x = np.array([2.0, 1.0, 0.1])
    print("Softmax of {} is {}".format(x, softmax(x)))  
    # Expected output: [0.65900114 0.24243297 0.09856589]

#%%
import numpy as np
import pandas as pd
def preprocessing_data (data: pd.DataFrame) -> pd.DataFrame:
    catagorical_cols = data.select_dtypes(include=['object']).columns
    pass    