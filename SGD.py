import numpy as np
import matplotlib.pyplot as plt

# Setting a random seed, feel free to change it and see different solutions.
np.random.seed(42)


# TODO: Fill in code in the function below to implement a gradient descent
# step for linear regression, following a squared error rule. See the docstring
# for parameters and returned variables.

def MSEStep(X, y, W, b, learn_rate = 0.005):
#    """
 #   This function implements the gradient descent step for squared error as a
  #  performance metric.
    
   # Parameters
   # #X : array of predictor features
   # y : array of outcome values
   # W : predictor feature coefficients
   # b : regression function intercept
   # learn_rate : learning rate

#    Returns
#    W_new : predictor feature coefficients following gradient descent step
#    b_new : intercept following gradient descent step
#   """
#    """
#   Gradient Descent step using Mean Squared Error
#    """

    # total number of points 
    n = len(y)

    # predection 
    y_pred = X.dot(W) + b

    # MSE Error
    error = y - y_pred

    # parameters update
    W_new = W + (learn_rate / n) * X.T.dot(error)
    b_new = b + (learn_rate / n) * error.sum()

    return W_new, b_new

X = np.random.rand(4)
y = np.random.rand(4)
W = np.zeros(4)
b = np.zeros(4)

W_new, b_new = MSEStep(X, y, W, b, learn_rate=0.005)
print("W before:", W)
print("W after:", W_new)
print("b before:", b)
print("b after:", b_new)

for step in range(10):
   W, b = MSEStep(X, y, W, b, learn_rate=0.005)
   print(f"step {step+1}: W={W[0]:.3f}, b={b[0]:.3f}")