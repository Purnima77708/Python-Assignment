from student import Marks

students = []

student1 = Marks(
    101,
    "Purnima Karanam",
    {"Math": 88, "Science": 92, "English": 75}
)

student2 = Marks(
    102,
    "Prasanthi",
    {"Math": 70, "Science": 65, "English": 80}
)

students.append(student1)
students.append(student2)
print("=" * 45)
print("         STUDENT DETAILS")
print("=" * 45)

for student in students:
    details = student.get_details()
    print("Student ID   :", details[0])
    print("Student Name :", details[1])
    print("Total Marks  :", student.get_total())
    print("-" * 45)
print("\n--- Operation 1: Total Number of Students ---")
count = len(students)
print("Total number of students:", count)
print("\n--- Operation 2: Student Names ---")
for student in students:
    details = student.get_details()
    print("Name:", details[1])
print("\n--- Operation 3: ID, Name, and Total Marks ---")
for student in students:
    details = student.get_details()
    print("ID:", details[0], "| Name:", details[1], "| Total Marks:", student.get_total())
print("\n--- Operation 4: Add New Subject to Purnima---")
student1._marks["History"] = 85
print("Added 'History: 85' to", student1.get_details()[1])
print("Updated marks:", student1._marks)
print("\n--- Operation 5: Update Existing Subject Mark for Bob ---")
student2._marks["Math"] = 78
print("Updated 'Math' mark to 78 for", student2.get_details()[1])
print("Updated marks:", student2._marks)
print("\n--- Operation 6: All Subjects of Purnima ---")
for subject in student1._marks:
    print("Subject:", subject)
print("\n--- Operation 7: All Marks of Prasanthi ---")
for subject in student2._marks:
    print("Mark:", student2._marks[subject])
print("\n--- Operation 8: Average Marks of Each Student ---")
for student in students:
    details = student.get_details()
    total = student.get_total()
    num_subjects = len(student._marks)
    average = total / num_subjects
    print("Name:", details[1], "| Average Marks:", round(average, 2))
print("\n--- Operation 9: Student with Highest Total Marks ---")
highest_student = students[0]
for student in students:
    if student.get_total() > highest_student.get_total():
        highest_student = student
details = highest_student.get_details()
print("Highest Marks Student:", details[1], "| Total:", highest_student.get_total())
print("\n--- Operation 10: Student Names in Reverse Order ---")
reversed_students = students[::-1]
for student in reversed_students:
    details = student.get_details()
    print("Name:", details[1])

print("\n" + "=" * 45)
print("         PROGRAM COMPLETE")
print("=" * 45)
