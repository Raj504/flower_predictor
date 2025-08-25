import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

# 1. Prepare your data
# Let's create some sample data where Y is roughly 2*X + 1 + some noise
X = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])  # Independent variable
y = np.array([3, 5, 7, 8, 11, 12, 15, 17, 18, 21]) # Dependent variable

# Scikit-learn expects X to be a 2D array (even if it's just one feature)
# So, we reshape X: (n_samples, n_features)
X_reshaped = X.reshape(-1, 1)
# print("Original X:", X)
# print("Reshaped X:\n", X_reshaped)

# 2. Create a Linear Regression model instance
model = LinearRegression()

# 3. Train the model (fit the line to the data)
model.fit(X_reshaped, y)

# 4. Get the coefficients
# The intercept (beta_0 or b0)
intercept = model.intercept_
# The slope (beta_1 or b1)
slope = model.coef_[0] # coef_ is an array, for one variable, it has one element

print(f"Equation of the line: y = {slope:.2f}x + {intercept:.2f}")

# 5. Make predictions (optional, but good to see)
y_pred = model.predict(X_reshaped)
# To predict for a new X value, e.g., X_new = 11
X_new = np.array([[11]]) # Must be 2D array
y_new_pred = model.predict(X_new)
print(f"Prediction for X=11: {y_new_pred[0]:.2f}")

# 6. Visualize the results
plt.figure(figsize=(8, 6))
plt.scatter(X, y, color='blue', label='Actual data') # Original data points
plt.plot(X, y_pred, color='red', linewidth=2, label='Fitted line') # Regression line
plt.xlabel("Independent Variable (X)")
plt.ylabel("Dependent Variable (y)")
plt.title("Simple Linear Regression with Scikit-learn")
plt.legend()
plt.grid(True)
plt.show()