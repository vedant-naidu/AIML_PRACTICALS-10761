
# Student Exam Performance Prediction
# Using Rule-Based System

# Take student details
name = input("Enter Student Name: ")

attendance = float(input("Enter Attendance Percentage: "))
marks = float(input("Enter Internal Marks (out of 100): "))

# Validate input
if attendance < 0 or attendance > 100 or marks < 0 or marks > 100:
    print("Invalid input! Enter values between 0 and 100.")

else:
    # Rule-based prediction
    if attendance >= 85 and marks >= 75:
        performance = "Excellent"

    elif attendance >= 75 and marks >= 60:
        performance = "Good"

    elif attendance >= 60 and marks >= 40:
        performance = "Average"

    else:
        performance = "Poor"

    # Display result
    print("\n----- Student Performance Report -----")
    print("Student Name:", name)
    print("Attendance:", attendance, "%")
    print("Internal Marks:", marks)
    print("Predicted Performance:", performance)

