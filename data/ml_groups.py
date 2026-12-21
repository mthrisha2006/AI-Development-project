# ==========================================
# DAY 6 - STUDENT STUDY HOURS CLUSTERING
# Machine Learning using K-Means Algorithm
# ==========================================
# Study hours per week for 8 students
students = {
    "Student 1": 1,
    "Student 2": 2,
    "Student 3": 2,
    "Student 4": 3,
    "Student 5": 9,
    "Student 6": 10,
    "Student 7": 11,
    "Student 8": 12
}
# Number of clusters
K = 2
# Initial cluster centres
centres = [1, 2]
print("=" * 50)
print("     STUDENT STUDY HOURS CLUSTERING")
print("=" * 50)
# K-Means iterations
for round_number in range(1, 5):
    # Create two empty groups
    groups = [[], []]
    # Assign students to nearest cluster
    for name, hours in students.items():
        distance1 = abs(hours - centres[0])
        distance2 = abs(hours - centres[1])
        if distance1 <= distance2:
            groups[0].append((name, hours))
        else:
            groups[1].append((name, hours))
    # Calculate new cluster centres
    centres = [
        round(sum(hours for name, hours in group) / len(group), 1)
        for group in groups
    ]
    # Display iteration results
    print("\nRound", round_number)
    for i, group in enumerate(groups):
        print("\nCluster", i + 1)
        for name, hours in group:
            print(name, "-", hours, "hours")
        print("New Centre:", centres[i])
print("\n" + "=" * 50)
print("       FINAL CLUSTERING RESULTS")
print("=" * 50)
for i, group in enumerate(groups):
    print("\nCluster", i + 1)
    for name, hours in group:
        print(name, "-", hours, "hours")
    print("Average Study Hours:", centres[i])
print("\nClustering completed successfully!")