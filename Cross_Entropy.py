import numpy as np
# TODO: complete the function
def cross_entropy(Y, P):
    """
    This function takes as input two lists Y and P, and returns the float
    corresponding to their cross-entropy.
    Cross-Entropy=− ∑(Y*log(P)) + (1-Y)*log(1-P)
    where Y is the true distribution and P is the predicted distribution.
    """
    # Convert Y and P to numpy arrays
    Y = np.array(Y)
    P = np.array(P)
    # Calculate the cross-entropy    
    cross_entropy = -np.sum(Y * np.log(P) + (1 - Y) * np.log(1 - P))
  
  
    return cross_entropy

# Example usage:
if __name__ == "__main__":
    Y = [1, 0, 0]
    P = [0.7, 0.2, 0.1]
    print("Cross-entropy of Y and P is {}".format(cross_entropy(Y, P))) 


   
