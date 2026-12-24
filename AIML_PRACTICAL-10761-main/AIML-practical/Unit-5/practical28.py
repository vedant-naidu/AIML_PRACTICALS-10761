
# Demonstration of Bias-Variance Tradeoff

import numpy as np
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# Generate sample dataset
X, y = make_moons(
    n_samples=300,
    noise=0.25,
    random_state=42
)

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.3,
    random_state=42
)

# Different model complexities
depths = [1, 2, 3, 5, 10, None]

print("Bias-Variance Tradeoff Demonstration")
print("-----------------------------------")

for depth in depths:

    # Create Decision Tree model
    model = DecisionTreeClassifier(
        max_depth=depth,
        random_state=42
    )

    # Train the model
    model.fit(X_train, y_train)

    # Predict training and testing data
    train_pred = model.predict(X_train)
    test_pred = model.predict(X_test)

    # Calculate accuracy
    train_accuracy = accuracy_score(
        y_train, train_pred
    )

    test_accuracy = accuracy_score(
        y_test, test_pred
    )

    print("\nMaximum Depth:", depth)
    print("Training Accuracy:",
          round(train_accuracy * 100, 2), "%")

    print("Testing Accuracy:",
          round(test_accuracy * 100, 2), "%")
