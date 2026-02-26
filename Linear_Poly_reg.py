import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
##
# Linear Regression 
bmi_life_model = LinearRegression()
bmi_life_data = pd.read_csv("bmi_and_life_expectancy.csv")
X = bmi_life_data[['BMI']]  
y = bmi_life_data[['Life expectancy']]
bmi_life_model.fit(X, y)    
new_bmi = [[21.07931]]
life_exp = bmi_life_model.predict(new_bmi)

# Polynomial Regression 

bmi_life_data = pd.read_csv("bmi_and_life_expectancy.csv")
X = bmi_life_data[['BMI']]  
y = bmi_life_data[['Life expectancy']]
Poly_Feature = PolynomialFeatures(degree=3)
X_poly = Poly_Feature.fit_transform(X)
poly_model = LinearRegression()
poly_model.fit(X_poly, y)
print(f"Intercept: {poly_model.intercept_}")
print(f"Coefficients: {poly_model.coef_}")

#x_new = np.linspace(-3,3.5,100).reshape(100,1)
x_new = np.linspace(X['x_var'].min(), X['x_var'].max(), 100).reshape(100,1)
x_new_poly = Poly_Feature.transform(x_new)
y_new = poly_model.predict(x_new_poly)

plt.scatter(X, y, label='Data Points')
plt.plot(x_new, y_new, color='red', label='Polynomial Regression Fit')
plt.xlabel('BMI')
plt.ylabel('Life Expectancy')
plt.title('Polynomial Regression: BMI vs Life Expectancy')
plt.show()


#x_new = np.linspace(X['BMI'].min(), X['BMI'].max(), 100).reshape(100,1)