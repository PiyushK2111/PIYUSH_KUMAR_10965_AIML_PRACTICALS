# Name: Piyush Kumar, ERP: 10965

# Experiment 27: Student Exam Performance Prediction

def predict_result(attendance, marks):
    if attendance >= 75 and marks >= 12:
        return "Likely to Pass"
    else:
        return "At Risk of Failing"

# Taking student details
name = input("Enter student name: ")
attendance = float(input("Enter attendance percentage: "))
marks = float(input("Enter internal marks (out of 30): "))

# Validate input
if attendance < 0 or attendance > 100 or marks < 0 or marks > 30:
    print("Invalid input!")
else:
    result = predict_result(attendance, marks)

    print("\n----- Student Performance Report -----")
    print("Student Name:", name)
    print("Attendance:", attendance, "%")
    print("Internal Marks:", marks, "/30")
    print("Predicted Result:", result)
