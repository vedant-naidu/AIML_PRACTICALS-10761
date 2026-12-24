
# Experiment 14: University Course Advisory System

# Available elective courses
courses = {
    "Artificial Intelligence": ["AI", "Programming", "Technology"],
    "Machine Learning": ["AI", "Python", "Data"],
    "Cyber Security": ["Security", "Networking", "Technology"],
    "Data Science": ["Data", "Python", "Mathematics"],
    "Web Development": ["Web", "Programming", "Design"],
    "Cloud Computing": ["Cloud", "Networking", "Technology"]
}

# Display available interests
print("Welcome to University Course Advisory System")

print("\nAvailable Interests:")
print("AI, Programming, Technology, Python, Data,")
print("Security, Networking, Mathematics, Web, Design, Cloud")

# Take student interests
interests = input("\nEnter your interests separated by commas: ")

# Convert input into a list
student_interests = [
    interest.strip().lower()
    for interest in interests.split(",")
]

# Recommend courses
recommendations = []

for course, required_interests in courses.items():

    match_count = 0

    for interest in required_interests:
        if interest.lower() in student_interests:
            match_count += 1

    if match_count > 0:
        recommendations.append((course, match_count))

# Sort recommendations according to matching interests
recommendations.sort(key=lambda x: x[1], reverse=True)

# Display recommendations
print("\nRecommended Elective Courses:")

if recommendations:

    for course, score in recommendations:
        print(course, "- Matching Interests:", score)

else:
    print("No suitable courses found.")
    print("Please enter interests from the available list.")
