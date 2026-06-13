class Student:

    def __init__(self, name):
        self.name = name
        self.subjects = {
            "Maths": [],
            "English": [],
            "Chemistry": [],
            "Physics": [],
            "Biology": [],
            "Economics": []
        }

    def add_scores(self):
        for subject in self.subjects:
            score = int(input(f"Enter {subject} score: "))
            self.subjects[subject].append(score)

        print("Scores added successfully!")

    def view_result(self):
        print(f"\nResult for {self.name}")

        for subject, scores in self.subjects.items():
            print(f"{subject}: {scores}")

    def calculate_total_average(self):

        total = 0
        count = 0

        for scores in self.subjects.values():
            total += sum(scores)
            count += len(scores)

        if count == 0:
            print("No scores available")
            return

        average = total / count

        if average >= 70:
            grade = "A"
        elif average >= 60:
            grade = "B"
        elif average >= 50:
            grade = "C"
        elif average >= 45:
            grade = "D"
        else:
            grade = "F"

        print(f"\nStudent: {self.name}")
        print(f"Total Score: {total}")
        print(f"Average Score: {average:.2f}")
        print(f"Grade: {grade}")


class School:

    def __init__(self):
        self.students = {}

    def add_student(self, name):

        if name in self.students:
            print("Student already exists")
        else:
            self.students[name] = Student(name)
            print("Student added successfully")

    def update_scores(self, name):

        if name in self.students:
            self.students[name].add_scores()
        else:
            print("Student not found")

    def view_student(self, name):

        if name in self.students:
            self.students[name].view_result()
        else:
            print("Student not found")

    def view_all_students(self):

        if not self.students:
            print("No students available")
            return

        for student in self.students:
            print(student)

    def show_total_average(self, name):

        if name in self.students:
            self.students[name].calculate_total_average()
        else:
            print("Student not found")


school = School()

# Initial Students

school.add_student("John")
school.add_student("Amarachukwu")
school.add_student("Maazi")
school.add_student("Paschal")
school.add_student("Sandra")
school.add_student("Kennedy")


while True:

    print("""
1. Add Student
2. Add/Update Scores
3. View Student Result
4. View All Students
5. Show Total and Average Score
6. Exit
""")

    choice = input("Choose an option: ")

    if choice == "1":

        name = input("Enter student name: ").capitalize()
        school.add_student(name)

    elif choice == "2":

        name = input("Enter student name: ").capitalize()
        school.update_scores(name)

    elif choice == "3":

        name = input("Enter student name: ").capitalize()
        school.view_student(name)

    elif choice == "4":

        school.view_all_students()

    elif choice == "5":

        name = input("Enter student name: ").capitalize()
        school.show_total_average(name)

    elif choice == "6":

        print("Goodbye")
        break

    else:

        print("Invalid option")