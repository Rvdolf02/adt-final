name = input("Enter your name: ")
address = input("Enter your address: ")
age = input("Enter your age: ")

print("\nAvailable courses:\n1. BSITn\2. BSCS\n")
course_choice = input("Choose your course: ")

courses = {"1": "BSIT", "2": "BSCS"}
course = courses.get(course_choice, "Unknown")

subjects = ["Programming", "Data Structures", "Networking"]
print("\nSubjects Offered:")
for s in subjects:
	print("-", s)

units = int(input("\nEnter total units: "))
rate = 250
total = units * rate

print("\n-- Enrollment Summary ---")
print("Name:", name)
print("Address:", address)
print("Age", age)
print("Course:", course)
print("Total Payment:", total)
print("Thank you for enrolling!")
print("---------------------------")
