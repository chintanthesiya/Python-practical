# 1. Base class: Student
class Student:
    def __init__(self, student_id, name, marks):
        # Check for missing student information
        if not student_id or not name:
            raise ValueError("Student ID and Name cannot be empty.")
        if not marks:
            raise ValueError("Marks cannot be empty.")

        self.student_id = student_id
        self.name = name
        self.marks = marks  # Dictionary: {"Subject": score}


# 2. Derived class: Result (inherits from Student)
class Result(Student):
    def __init__(self, student_id, name, marks):
        super().__init__(student_id, name, marks)
        self.total = 0
        self.average = 0.0
        self.grade = ""

    # 4. Calculate total, average, and grade
    def calculate_result(self):
        self.total = sum(self.marks.values())
        self.average = self.total / len(self.marks)

        if self.average >= 90:
            self.grade = "A+"
        elif self.average >= 80:
            self.grade = "A"
        elif self.average >= 70:
            self.grade = "B"
        elif self.average >= 60:
            self.grade = "C"
        elif self.average >= 50:
            self.grade = "D"
        else:
            self.grade = "F"

    def display(self):
        print(f"\nID: {self.student_id} | Name: {self.name}")
        print("Marks:", self.marks)
        print(f"Total: {self.total} | Average: {self.average:.2f} | Grade: {self.grade}")


# 6. List to store multiple students
students_list = []

def add_student():
    try:
        student_id = input("\nEnter Student ID: ").strip()
        name = input("Enter Student Name: ").strip()

        # Check for missing info early
        if student_id == "" or name == "":
            raise ValueError("Missing student information! ID and Name are required.")

        # 3. Dictionary to store subject marks
        marks = {}
        num_subjects = int(input("How many subjects? "))

        if num_subjects <= 0:
            raise ValueError("Number of subjects must be greater than 0.")

        for i in range(num_subjects):
            subject = input(f"Enter name of subject {i + 1}: ").strip()
            if subject == "":
                raise ValueError("Subject name cannot be empty.")

            # Taking mark input (raises ValueError if non-numeric)
            score = float(input(f"Enter marks for {subject} (0-100): "))

            # Check if marks are outside 0-100
            if score < 0 or score > 100:
                raise ValueError("Marks must be between 0 and 100.")

            marks[subject] = score

        # Create Result object and calculate everything
        student = Result(student_id, name, marks)
        student.calculate_result()
        students_list.append(student)
        print("Student record added successfully!")

    # 5. Exception handling
    except ValueError as e:
        print(f"Input Error: {e}")
    except Exception as e:
        print(f"Something went wrong: {e}")


# 7. Find and display the student with the highest average
def display_topper():
    if not students_list:
        print("\nNo student records found.")
        return

    topper = students_list[0]
    for student in students_list:
        if student.average > topper.average:
            topper = student

    print("\n--- Topper (Highest Average) ---")
    topper.display()


# Main menu loop
while True:
    print("\n=== Student Result Management ===")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Show Topper")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ").strip()

    if choice == "1":
        add_student()
    elif choice == "2":
        if not students_list:
            print("\nNo records to display.")
        else:
            for s in students_list:
                s.display()
    elif choice == "3":
        display_topper()
    elif choice == "4":
        print("Exiting program...")
        break
    else:
        print("Invalid choice. Please enter 1, 2, 3, or 4.")
