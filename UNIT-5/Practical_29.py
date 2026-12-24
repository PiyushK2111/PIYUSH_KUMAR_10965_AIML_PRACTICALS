# Name: Piyush Kumar, ERP: 10965

# Experiment 29: Accuracy Using Confusion Matrix

from sklearn.metrics import confusion_matrix, accuracy_score

# Actual and predicted values
actual = [1, 0, 1, 1, 0, 0, 1, 0, 1, 0]
predicted = [1, 0, 1, 0, 0, 1, 1, 0, 1, 0]

# Generate confusion matrix
cm = confusion_matrix(actual, predicted)

# Extract TP, TN, FP and FN
tn, fp, fn, tp = cm.ravel()

# Calculate accuracy
accuracy = accuracy_score(actual, predicted)

# Display results
print("Confusion Matrix:")
print(cm)

print("\nTrue Positive:", tp)
print("True Negative:", tn)
print("False Positive:", fp)
print("False Negative:", fn)

print("\nAccuracy:", round(accuracy * 100, 2), "%")
