
# Weather Prediction using Naive Bayes

from sklearn.naive_bayes import GaussianNB
import numpy as np

# Training data
# Features: [Humidity, Temperature]
X = np.array([
    [30, 35],
    [35, 32],
    [40, 30],
    [60, 28],
    [65, 25],
    [70, 27],
    [85, 22],
    [90, 20],
    [80, 23]
])

# Weather labels
# 0 = Sunny, 1 = Cloudy, 2 = Rainy
y = np.array([
    0, 0, 0,
    1, 1, 1,
    2, 2, 2
])

# Create and train the model
model = GaussianNB()
model.fit(X, y)

# Take input from user
humidity = float(input("Enter humidity (%): "))
temperature = float(input("Enter temperature (C): "))

# Predict weather
prediction = model.predict([[humidity, temperature]])

# Weather names
weather = ["Sunny", "Cloudy", "Rainy"]

print("\nPredicted Weather:", weather[prediction[0]])

# Display probability of each condition
probabilities = model.predict_proba([[humidity, temperature]])

print("\nPrediction Probabilities:")
for i in range(len(weather)):
    print(weather[i], ":", round(probabilities[0][i] * 100, 2), "%")
