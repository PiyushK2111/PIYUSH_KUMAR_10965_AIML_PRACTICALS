# Name: Piyush Kumar, ERP: 10965

# Experiment 14: University Course Advisory System

courses = {
    "Artificial Intelligence": ["ai", "python", "machine learning"],
    "Web Development": ["html", "css", "javascript"],
    "Data Science": ["python", "statistics", "data"],
    "Cyber Security": ["security", "networking", "hacking"],
    "Cloud Computing": ["cloud", "networking", "aws"],
    "App Development": ["java", "android", "mobile"]
}

print("University Course Advisory System")

interests = input("Enter your interests (comma separated): ")
interests = interests.lower().split(",")

recommendations = []

for course, skills in courses.items():
    for interest in interests:
        if interest.strip() in skills:
            recommendations.append(course)
            break

if recommendations:
    print("\nRecommended Elective Courses:")
    for course in recommendations:
        print("-", course)
else:
    print("No matching courses found.")
