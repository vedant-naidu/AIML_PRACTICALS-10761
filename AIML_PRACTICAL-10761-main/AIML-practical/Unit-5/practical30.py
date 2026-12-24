
# Experiment 30: Loan Approval Classification

from sklearn.metrics import precision_score
from sklearn.metrics import recall_score
from sklearn.metrics import f1_score
from sklearn.metrics import confusion_matrix

# Function for loan approval
def loan_approval(income, credit_score, age):
    
    if income >= 30000 and credit_score >= 650 and age >= 21:
        return 1  # Approved
    else:
        return 0  # Rejected


# Applicant details
applicants = [
    [40000, 750, 25],
    [25000, 600, 30],
    [50000, 700, 35],
    [20000, 550, 22],
    [35000, 680, 28],
    [45000, 720, 40],
    [28000, 620, 26],
    [60000, 800, 45],
    [32000, 660, 24],
    [22000, 580, 29]
]

# Actual loan approval results
actual = [1, 0, 1, 0, 1, 1, 0, 1, 0, 0]

# Predict loan approval
predicted = []

for applicant in applicants:
    income = applicant[0]
    credit_score = applicant[1]
    age = applicant[2]

    result = loan_approval(income, credit_score, age)
    predicted.append(result)

# Display predictions
print("Loan Approval Predictions:")

for i in range(len(predicted)):
    if predicted[i] == 1:
        print("Applicant", i + 1, ": Approved")
    else:
        print("Applicant", i + 1, ": Rejected")

# Evaluate the model
precision = precision_score(actual, predicted)
recall = recall_score(actual, predicted)
f1 = f1_score(actual, predicted)

# Display confusion matrix
cm = confusion_matrix(actual, predicted)

print("\nConfusion Matrix:")
print(cm)

# Display evaluation metrics
print("\nPrecision:", round(precision, 2))
print("Recall:", round(recall, 2))
print("F1-Score:", round(f1, 2))
