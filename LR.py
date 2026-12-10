# Linear Regression Model to Predict Salary Based on Years of Experience
from sklearn.linear_model import LinearRegression
# Step 1: Input data (years of experience)
X = [[1], [2], [3], [4], [5]]
# Step 2: Output data (salary)
y = [25000, 30000, 35000, 40000, 45000]
# Step 3: Create the model
model = LinearRegression()
# Step 4: Train the model
model.fit(X, y)
# Step 5: Take input from the user
experience = float(input("Enter years of experience: "))
# Step 6: Make prediction
prediction = model.predict([[experience]])
# Step 7: Display the result
print("Predicted salary:", round(prediction[0], 2))
