# Name: Piyush Kumar, ERP: 10965

# Experiment 25: Naive Bayes Classification Using Scikit-learn

from sklearn.naive_bayes import GaussianNB

# Dataset: [Temperature, Humidity]
X = [
    [30, 70],
    [25, 80],
    [35, 60],
    [20, 90],
    [28, 75],
    [32, 65],
    [22, 85],
    [33, 68]
]

# Target classes
y = ["No", "No", "Yes", "No", "Yes", "Yes", "No", "Yes"]

# Create and train the Naive Bayes model
model = GaussianNB()
model.fit(X, y)

# New observation
new_data = [[30, 70]]

# Predict the class
prediction = model.predict(new_data)

# Calculate class probabilities
probabilities = model.predict_proba(new_data)

print("Temperature:", new_data[0][0])
print("Humidity:", new_data[0][1])

print("\nClass Probabilities:")

for label, probability in zip(model.classes_, probabilities[0]):
    print(label, ":", round(probability * 100, 2), "%")

print("\nPredicted Result:", prediction[0])
