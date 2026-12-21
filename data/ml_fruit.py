import math
# =====================================
# DAY 6 - FRUIT CLASSIFICATION USING KNN
# =====================================
# Training data: (weight, width), fruit name
train = [
    ((150, 7.0), "Apple"),
    ((170, 7.4), "Apple"),
    ((140, 6.8), "Apple"),
    ((110, 4.0), "Banana"),
    ((120, 3.8), "Banana"),
    ((105, 4.2), "Banana"),
    ((130, 4.0), "Banana"),
    ((132, 4.2), "Banana"),
    ((125, 4.1), "Banana"),
]
# Number of nearest neighbors
K = 3
# Calculate distance between two fruits
def calculate_distance(point1, point2):
    return math.dist(point1, point2)
# Predict the fruit using KNN
def predict(item):
    distances = []
    # Calculate distance from every training example
    for features, label in train:
        distance = calculate_distance(features, item)
        distances.append((distance, label))
    # Sort based on distance
    distances.sort()
    # Select the closest K neighbors
    nearest_neighbors = distances[:K]
    # Count votes
    apple_votes = 0
    banana_votes = 0
    for distance, label in nearest_neighbors:
        if label == "Apple":
            apple_votes += 1
        else:
            banana_votes += 1
    # Majority voting
    if apple_votes > banana_votes:
        return "Apple"
    return "Banana"
# Test data
test = [
    ((160, 7.2), "Apple"),
    ((115, 3.9), "Banana"),
    ((135, 4.1), "Banana"),
]
# Calculate accuracy
correct = 0
print("=" * 45)
print("       FRUIT CLASSIFICATION SYSTEM")
print("=" * 45)
for features, actual in test:
    prediction = predict(features)
    if prediction == actual:
        correct += 1
    print("\nWeight:", features[0], "grams")
    print("Width:", features[1], "cm")
    print("Predicted:", prediction)
    print("Actual:", actual)
    if prediction == actual:
        print("Result: Correct")
    else:
        print("Result: Incorrect")
# Final accuracy
accuracy = (correct / len(test)) * 100
print("\n" + "=" * 45)
print("Correct Predictions:", correct, "out of", len(test))
print("Model Accuracy:", accuracy, "%")
print("=" * 45)