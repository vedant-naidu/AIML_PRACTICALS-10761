
# Experiment 29: Accuracy using Confusion Matrix

# Import confusion_matrix
from sklearn.metrics import confusion_matrix

# Actual values
actual = [1, 0, 1, 1, 0, 1, 0, 0, 1, 0]

# Predicted values
predicted = [1, 0, 1, 0, 0, 1, 1, 0, 1, 0]

# Calculate confusion matrix
cm = confusion_matrix(actual, predicted)

# Extract TP, TN, FP and FN
TN, FP, FN, TP = cm.ravel()

# Calculate accuracy
accuracy = (TP + TN) / (TP + TN + FP + FN)

# Convert into percentage
accuracy_percentage = accuracy * 100

# Display results
print("Confusion Matrix:")
print(cm)

print("\nTrue Positive (TP):", TP)
print("True Negative (TN):", TN)
print("False Positive (FP):", FP)
print("False Negative (FN):", FN)

print("\nAccuracy:", accuracy_percentage, "%")
