# Name: Piyush Kumar, ERP: 10965

# Experiment 30: Rule-Based Loan Approval Classification

from sklearn.metrics import precision_score, recall_score, f1_score

# Dataset: [Income, Credit Score, Existing Loan]
X = [
    [40000, 750, 0],
    [20000, 600, 1],
    [50000, 800, 0],
    [30000, 700, 0],
    [15000, 550, 1],
    [45000, 720, 0],
    [22000, 650, 1],
    [35000, 680, 0],
    [18000, 580, 1],
    [60000, 850, 0]
]

# Actual results: 1 = Approved, 0 = Rejected
actual = [1, 0, 1, 1, 0, 1, 0, 1, 0, 1]

# Rule-based classifier
def loan_prediction(income, credit_score, existing_loan):
    if income >= 25000 and credit_score >= 650 and existing_loan == 0:
        return 1
    else:
        return 0

# Generate predictions
predicted = []
for applicant in X:
    result = loan_prediction(
        applicant[0], applicant[1], applicant[2]
    )
    predicted.append(result)

# Evaluate classifier
precision = precision_score(actual, predicted)
recall = recall_score(actual, predicted)
f1 = f1_score(actual, predicted)

# Display results
print("Actual Results:   ", actual)
print("Predicted Results:", predicted)

print("\nPrecision:", round(precision, 2))
print("Recall:", round(recall, 2))
print("F1-Score:", round(f1, 2))
