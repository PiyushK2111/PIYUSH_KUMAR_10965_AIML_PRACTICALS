# Name: Piyush Kumar, ERP: 10965

# Experiment 28: Demonstrating Bias-Variance Tradeoff

from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

# Generate dataset
X, y = make_moons(n_samples=300, noise=0.25, random_state=42)

# Split dataset into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# Test different K values
k_values = [1, 3, 5, 15, 30, 50]
print("K\tTrain Accuracy\tTest Accuracy")
for k in k_values:

    # Create KNN classifier
    model = KNeighborsClassifier(n_neighbors=k)

    # Train the model
    model.fit(X_train, y_train)

    # Calculate accuracy
    train_accuracy = model.score(X_train, y_train)
    test_accuracy = model.score(X_test, y_test)

    print(k, "\t", round(train_accuracy, 2),
          "\t\t", round(test_accuracy, 2))
