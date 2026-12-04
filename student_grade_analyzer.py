print("       STUDENT GRADE ANALYZER")
print("Welcome to Student Grade Analyzer!")
print("Analyze student marks and performance.")

# collect the student's details.
student_name = input("Enter Student Name: ")
roll_number = input("Enter Roll Number: ")

print("\nStudent Information")
print("Name:", student_name)
print("Roll Number:", roll_number)

#Accept subject marks
subjects = [
    "Python",
    "Mathematics",
    "Database Management",
    "Computer Networks",
    "Operating Systems"
]

marks = []

for subject in subjects:
    mark = float(input("Enter marks for " + subject + ": "))
    marks.append(mark)

print("\nSubject Marks:")

for i in range(len(subjects)):
    print(subjects[i], ":", marks[i])

#Calculate total and average marks
total_marks = sum(marks)

average_marks = total_marks / len(marks)

percentage = (total_marks / 500) * 100

print("\nTotal Marks:", total_marks)
print("Average Marks:", average_marks)
print("Percentage:", percentage, "%")

#Determine student grade
if percentage >= 90:
    grade = "A+"

elif percentage >= 80:
    grade = "A"

elif percentage >= 70:
    grade = "B"

elif percentage >= 60:
    grade = "C"

elif percentage >= 50:
    grade = "D"

else:
    grade = "F"

print("Grade:", grade)

#Determine pass/fail status
if all(mark >= 35 for mark in marks):
    result = "PASS"
else:
    result = "FAIL"

print("Result:", result)

#Generate the final performance report
student_report = {
    "Name": student_name,
    "Roll Number": roll_number,
    "Subject Marks": marks,
    "Total Marks": total_marks,
    "Average": average_marks,
    "Percentage": percentage,
    "Grade": grade,
    "Result": result
}

print("\n========== STUDENT REPORT ==========")

for key, value in student_report.items():
    print(key, ":", value)

print("====================================")