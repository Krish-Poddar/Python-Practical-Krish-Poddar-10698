# Name: Krish Poddar | Roll No: RU-25-10698 | Unit: 1 | Question: 1.3
students = []
n = int(input("Enter number of students: "))

for _ in range(n):
    roll = input("Roll number: ")
    name = input("Student name: ")
    marks = tuple(float(input(f"Marks in subject {i + 1}: ")) for i in range(4))
    students.append((roll, name, marks))

student_data = tuple(students)  # Nested tuple structure
results = []
subject_totals = [0.0] * 4
passed_all = 0

for roll, name, marks in student_data:
    total = sum(marks)
    percentage = total / 4
    if percentage >= 90:
        grade = "A"
    elif percentage >= 75:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 40:
        grade = "D"
    else:
        grade = "F"

    results.append((roll, name, total, percentage, grade))
    for i, mark in enumerate(marks):
        subject_totals[i] += mark
    if all(mark >= 40 for mark in marks):
        passed_all += 1

print("\n--- Student Results ---")
for result in results:
    print(f"Roll: {result[0]} | Name: {result[1]} | Total: {result[2]:.1f}/400 | "
          f"Percentage: {result[3]:.2f}% | Grade: {result[4]}")

print("\nClass topper:", max(results, key=lambda x: x[3]))
print("Lowest scorer:", min(results, key=lambda x: x[3]))
print("Subject-wise averages:", [round(total / n, 2) for total in subject_totals])
print("Students passing all subjects:", passed_all)
print("Ranked names:", tuple(x[1] for x in sorted(results, key=lambda x: x[3], reverse=True)))
