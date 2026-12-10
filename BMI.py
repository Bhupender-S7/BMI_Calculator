from sklearn.linear_model import LinearRegression
#height
Height =[[150],[155],[160],[165],[170],[175],[180]]
weight = [20,21,22,23,24,25,26]

model =LinearRegression()
model.fit(Height,weight)

height = float(input("Enter your height in cm: "))  
prediction=model.predict([[height]])

print("Predicted BMI:",round(prediction[0], 2))


#
# Import Linear Regression from Scikit-learn
# from sklearn.linear_model import LinearRegression

# Step 1: Training data
# Height is measured in meters
# Weight is measured in kilograms

# X = [ [1.50, 45], [1.55, 50], [1.60, 55], [1.65, 60], [1.70, 65],[1.75, 70],[1.80, 75],[1.85, 80],[1.90, 85],[1.95, 90]]

# Step 2: Actual BMI values (target/output)
# y = [20.00,20.81,21.48,22.04,22.49,22.86,23.15, 23.37,23.55,23.67]

# Step 3: Create Linear Regression model
# model = LinearRegression()

# Step 4: Train the model
# model.fit(X, y)

# print("BMI Calculator:")

# Step 5: Take input from user
# height = float(input("Enter your height in meters: "))
# weight = float(input("Enter your weight in kg: "))

# Step 6: Predict BMI
# prediction = model.predict([[height, weight]])

# Step 7: Display predicted BMI
# bmi = prediction[0]
# print("\nYour Predicted BMI is:", round(bmi, 2))
# Step 8: Display BMI category
# if bmi < 18.5:
#     print("Category: Underweight")
# elif bmi < 25:
#     print("Category: Normal weight")
# elif bmi < 30:
#     print("Category: Overweight")
# else:
#     print("Category: Obesity")
