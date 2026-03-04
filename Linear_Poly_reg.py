import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.preprocessing import PolynomialFeatures
import sys


# Linear Regression 
#load and desplay the data
bmi_life_data = pd.read_csv("bmi_and_life_expectancy.csv")
print(bmi_life_data.head())
# Scatter plot to visualize the relationship between BMI and Life Expectancy
sns.scatterplot(x='BMI', y='Life expectancy', data=bmi_life_data, color='blue', s=100)
plt.title('BMI vs Life Expectancy')
plt.xlabel('BMI')
plt.ylabel('Life Expectancy')
plt.grid()
plt.show()
#Define independent and dependent variables 
X = bmi_life_data[['BMI']]  
y = bmi_life_data['Life expectancy']
#train the model
bmi_life_model = LinearRegression()
bmi_life_model.fit(X, y)    
#print Model parameters coefficients and intercept
print(f"Intercept: {bmi_life_model.intercept_}")
print(f"Coefficients: {bmi_life_model.coef_}")

# plot the regression line
sns.scatterplot(x='BMI', y='Life expectancy', data=bmi_life_data, color='blue', s=100, label='actual data')
plt.plot(X, bmi_life_model.predict(X), color='red', label='Linear Regression Fit')
plt.title('BMI vs Life Expectancy with Linear Regression Fit')
plt.xlabel('BMI')
plt.ylabel('Life Expectancy')
plt.grid()
plt.legend()
#plt.show()



# predict and display result     
life_exp_pred = bmi_life_model.predict(X)
bmi_life_data['Predicted Life Expectancy'] = life_exp_pred
#print(bmi_life_data.head())

#example 
new_bmi = [[21.07931]]
life_exp = bmi_life_model.predict(new_bmi)
#print(f"Predicted life expectancy for BMI {new_bmi[0][0]}: {life_exp[0]:.2f} years")

# Evaluate the model evaluation Metrics
mse = mean_squared_error(y, life_exp_pred)
r2 = r2_score(y, life_exp_pred)
print(f"Mean Squared Error: {mse:.2f}")
print(f"R-squared: {r2:.2f}")


#sys.exit()


#%%
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import PolynomialFeatures
import sys

# Polynomial Regression 
#load and desplay the data
bmi_life_data = pd.read_csv("bmi_and_life_expectancy.csv")

# Scatter plot to visualize the relationship between BMI and Life Expectancy
#sns.pairplot(bmi_life_data)
#plt.suptitle('Pairplot of BMI and Life Expectancy', y=1.02)
#plt.show()

#define independent and dependent variables ( input and output)
X = bmi_life_data[['BMI']]  
y = bmi_life_data['Life expectancy']

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

#train the model
bmi_life_model = LinearRegression()
bmi_life_model.fit(X_train, y_train)
print(f"Intercept: {bmi_life_model.intercept_}")
print(f"Coefficients: {bmi_life_model.coef_}")

# if we have many features we can use the following code to display the coefficients for each feature
# feature_names = X_train.columns
# coefficients = bmi_life_model.coef_
# for feature, coef in zip(feature_names, coefficients):
#     print(f"{feature}: {coef}")

# predict and plot the regression line actual vS predicted 
y_pred = bmi_life_model.predict(X_test)
#sns.scatterplot(x=y_test, y=y_pred, color='green', label='Predicted vs Actual')
#plt.plot([y.min(), y.max()], [y.min(), y.max()], color='red', label='Perfect Fit')
#plt.title('Actual vs Predicted Life Expectancy')
#plt.xlabel('Actual Life Expectancy')
#plt.ylabel('Predicted Life Expectancy')
#plt.grid()
#plt.legend()
#plt.show()

#evaluate the model evaluation Metrics
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)
print(f"Mean Absolute Error: {mae:.2f}")
print(f"Mean Squared Error: {mse:.2f}") 
print(f"Root Mean Squared Error: {rmse:.2f}")
print(f"R-squared: {r2:.2f}")





# define and train the polynomial regression model
Poly_Feature = PolynomialFeatures(degree=3)
X_poly = Poly_Feature.fit_transform(X_train)
poly_model = LinearRegression()
poly_model.fit(X_poly, y_train)
Y_Poly_pred = poly_model.predict(X_poly)

#calculate the evaluation metrics for the polynomial regression model
mae_poly = mean_absolute_error(y_train, Y_Poly_pred)
mse_poly = mean_squared_error(y_train, Y_Poly_pred)
rmse_poly = np.sqrt(mse_poly)
r2_poly = r2_score(y_train, Y_Poly_pred)
print(f"Mean Absolute Error poly: {mae_poly:.2f}")
print(f"Mean Squared Error poly: {mse_poly:.2f}") 
print(f"Root Mean Squared Error poly: {rmse_poly:.2f}")
print(f"R-squared poly: {r2_poly:.2f}")
# visualize the polynomial regression fit

print(f"Intercept: {poly_model.intercept_}")
print(f"Coefficients: {poly_model.coef_}")

#print the polynomial regression equation y=f(x)
""" res = "y = f(x) = " + str(poly_model.intercept_[0])

for i,r in enumerate(poly_model.coef_[0]):
    res = res + " + {}*x^{}".format("%.2f" % r, i)

print (res) """

plt.scatter(X, y, color='blue')
plt.scatter(X_train, Y_Poly_pred, color='red', label='Training Data')
plt.xlabel('BMI')
plt.ylabel('Life Expectancy')
plt.title('Polynomial Regression: BMI vs Life Expectancy')
plt.grid()
plt.legend()
plt.show()





#x_new = np.linspace(-3,3.5,100).reshape(100,1)
#x_new = np.linspace(X['x_var'].min(), X['x_var'].max(), 100).reshape(100,1)
#x_new_poly = Poly_Feature.transform(x_new)
#y_new = poly_model.predict(x_new_poly)
#plt.scatter(X, y, label='Data Points')
#plt.plot(x_new, y_new, color='red', label='Polynomial Regression Fit')
#x_new = np.linspace(X['BMI'].min(), X['BMI'].max(), 100).reshape(100,1)

