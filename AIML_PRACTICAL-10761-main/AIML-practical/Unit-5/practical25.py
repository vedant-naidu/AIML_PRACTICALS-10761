
# Naive Bayes Classification using Python

from sklearn.naive_bayes import GaussianNB
import numpy as np

# Dataset
# Features: [Temperature, Humidity]

X = np.array([
    [30, 70],
    [25, 80],
    [35, 60],
    [20, 90],
    [28, 75],
    [32, 65]
])

# Labels
# 1 = Play Cricket
# 0 = Don't Play Cricket

y = np.array([1, 0, 1, 0, 1, 1])

# Create Naive Bayes model
model = GaussianNB()

# Train the model
model.fit(X, y)

# New observation
new_data = np.array([[29, 72]])

# Predict class
prediction = model.predict(new_data)

# Calculate probabilities
probability = model.predict_proba(new_data)

print("New Data: Temperature = 29, Humidity = 72")

print("\nClassification Result:")

if prediction[0] == 1:
    print("Prediction: Play Cricket")
else:
    print("Prediction: Don't Play Cricket")

print("\nClass Probabilities:")

print("Don't Play Cricket:",
      round(probability[0][0] * 100, 2), "%")

print("Play Cricket:",
      round(probability[0][1] * 100, 2), "%")
