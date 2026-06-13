students={
    "John": {
        "Maths":[],
        "English":[],
        "Chemistry":[],
        "Physics":[],
        "Biology":[],
        "Economics":[]
        },

    "Amarachukwu": {
        "Maths":[],
        "English":[],
        "Chemistry":[],
        "Physics":[],
        "Biology":[],
        "Economics":[]
        },

    "Maazi": {
        "Maths":[],
        "English":[],
        "Chemistry":[],
        "Physics":[],
        "Biology":[],
        "Economics":[]
        },

    "Paschal": {
        "Maths":[],
        "English":[],
        "Chemistry":[],
        "Physics":[],
        "Biology":[],
        "Economics":[]
        },

    "Sandra": {
        "Maths":[],
        "English":[],
        "Chemistry":[],
        "Physics":[],
        "Biology":[],
        "Economics":[]
        },

    "Kennedy": {
        "Maths":[],
        "English":[],
        "Chemistry":[],
        "Physics":[],
        "Biology":[],
        "Economics":[]
        }
}


#                   Menu System
while True:

    print(f'''

    1. Add Student
    2. Add/Update Scores
    3. View Student Result
    4. View All Students
    5. Show Total and Average Score
    6. Exit

    ''')

    user_input = input(f"Choose an option! ")

    if user_input == "1":
        new_student = input(f'Please input the name of the new student: ')
        students[new_student] = {
        "Maths":[],
        "English":[],
        "Chemistry":[],
        "Physics":[],
        "Biology":[],
        "Economics":[]
        }
        for details in students.items():
            print(details)


    elif user_input == "2":
        student_name = input("Enter student name: ").capitalize()
        if student_name in students:
            for subject in students[student_name]:
                score = int(
                    input(f"Enter {subject} score: ")
                )
                students[student_name][subject].append(score)
            print("All scores added successfully")
            print(students[student_name])
        else:
            print("Student not found")


    elif user_input == "3":
        student_name = input("Enter student name: ").capitalize()
        if student_name in students:
            print(students[student_name])
        else:
            print("Wrong name, try again!")

    
    
    elif user_input == "4":
        for items in students.items():
            print(items)
            

    elif user_input == "5":
        student_name = input("Enter student name: ").capitalize()
        if student_name in students:
            total = 0
            count = 0
            for subject in students[student_name]:
                scores = students[student_name][subject]
                total += sum(scores)
                count += len(scores)
            if count == 0:
                print("No scores available yet")
            else:
                average = total / count
                print(f"Total Score: {total}")
                print(f"Average Score: {average:.2f}")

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
            
            print(f'Grade: {grade}')

        else:
            print("Student not found")
                

    elif user_input == "6":
        break 