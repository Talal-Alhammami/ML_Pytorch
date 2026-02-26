import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import Ridge, Lasso, LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from sklearn.preprocessing import StandardScaler

#sys.exit()
### 2. Fitting a Line Through Data
np.random.seed(0)
X = 2 * np.random.rand(100, 1)
y = 4 + 3 * X + np.random.randn(100, 1) 

# Linear Model

lin_reg = LinearRegression()
lin_reg.fit(X, y)



""" plt.scatter(x, y, label='Data Points')
plt.plot(x, lin_reg.predict(x), color='red')
#plt.plot(x_new_poly, y_new, color='green')
plt.legend(['Linear Fit', 'Polynomial Fit', 'Data Points'])
plt.grid()
plt.tight_layout()

plt.title("Linear Regression Fit")
plt.xlabel("x")
plt.ylabel("y")
plt.show() """

## 3. Sensitivity to Outliers
""" ### 3. Sensitivity to Outliers

X_out = np.vstack([X, [[2.5]]]) # يضيف نقطة شاذة الى اسفل المصفوفة ذات نفس العمود
y_out = np.vstack([y, [[40]]])  # Add a strong outlier


lin_reg_out = LinearRegression().fit(X_out, y_out)

plt.scatter(X_out, y_out)
plt.plot(X_out, lin_reg_out.predict(X_out), color='orange', label="With Outlier")
plt.plot(X, lin_reg.predict(X), color='red', label="Original")
plt.legend()
plt.title("Impact of Outliers")
plt.xlabel('X')
plt.ylabel('y')
plt.show() """


# Polynomial Model

""" poly_features = PolynomialFeatures(degree=3)
x_poly = poly_features.fit_transform(X)
lin_poly = LinearRegression().fit(x_poly, y)

plt.scatter(X, y)
X_range = np.linspace(0, 2, 100).reshape(-1, 1)
X_range_poly = poly_features.transform(X_range)
plt.plot(X_range, lin_poly.predict(X_range_poly), color='green')
plt.title("Polynomial Regression")
plt.xlabel('X')
plt.ylabel('y')
plt.show() """

### 4. Regularization 
# Ridge Regression   vs Lasso Regression

poly = PolynomialFeatures(degree=9)
X_poly = poly.fit_transform(X)

# 1. Linear Regression
lin_poly = LinearRegression().fit(X_poly, y)

# 2. Ridge Regression
ridge_poly = Ridge(alpha=1.0).fit(X_poly, y)

# 3. Lasso Regression
lasso_poly = Lasso(alpha=1e-3, max_iter=10000).fit(X_poly, y)

# Plotting
X_range = np.linspace(0, 2, 100).reshape(-1, 1)
X_range_poly = poly.transform(X_range)

plt.figure(figsize=(8, 5))
plt.scatter(X, y, label='Data')

plt.plot(X_range, lin_poly.predict(X_range_poly), label="Linear (deg=9)", color='green')
plt.plot(X_range, ridge_poly.predict(X_range_poly), label="Ridge", linestyle='--', color='blue')
plt.plot(X_range, lasso_poly.predict(X_range_poly), label="Lasso", linestyle='-.', color='red')

plt.title("Linear Regression (degree=9) with Regularization")
plt.xlabel('X')
plt.ylabel('y')
plt.legend()
plt.show()
# Coefficient Comparison
plt.figure(figsize=(8, 4))
plt.plot(ridge_poly.coef_, 'o', label='Ridge Coefficients')
plt.plot(lasso_poly.coef_, 'x', label='Lasso Coefficients')
plt.title("Comparison of Model Coefficients (degree=9)")
plt.xlabel("Feature Index")
plt.ylabel("Coefficient Value")
plt.legend()
plt.grid(True)
plt.show()
sys.exit()


train_data = pd.read_csv("data_regularization.csv", header = None) 
#, names = ['x_var', 'y_var'])
x = train_data.iloc[:, :-1]  # جميع الصفوف و كل الأعمدة ما عدا الأخير 
y = train_data.iloc[:, -1]    # جميع الصفوف و العمود الأخير فقط
#print('x.shape =', x.shape, ' y.shape =', y.shape)
scaler = StandardScaler()
X_scaled = StandardScaler().fit_transform(x)
Lasso_reg = Lasso()
Lasso_reg.fit(X_scaled, y)
print(f'Lasso coefficients before Poly Features: {Lasso_reg.coef_}')




Lasso_reg = Lasso() 
Lasso_reg.fit(x, y)
print(f'Lasso coefficients: {Lasso_reg.coef_}')

