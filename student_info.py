# 1. Welcome and Student Information

print("Welcome to Zeekon Academy Exams")

while True:

    stored_name1 = "Iloduba Johnkennedy Chukwuemeka"
    stored_name2 = "Mbah Amarachi Anastasia"

    student = input("Enter the name of student: ").title()

    instructions = f"""
    INSTRUCTIONS FOR CANDIDATES
This examination consists of 10 multiple-choice questions.
You are required to answer all questions.
Each question carries equal marks.
The total time allotted for this examination is 20 minutes.
Each question has four options (A-D). Select the one best answer.
To select an answer, type the option you believe is correct.
No external materials, communication devices, or assistance are allowed during the examination.
Any form of malpractice may lead to disqualification.
Read each question carefully before typing your answer.
"""
    
 
    if student == stored_name1 or student == stored_name2:
        print(instructions)
        break
    else:
        print("Invalid name. Please enter a valid student name.")
       
while True:
    statement = input("Type “Start” to start the exam: ").lower()
    if statement == "start".lower():
        print("Exam started. Good luck!")
        break
    else:
        print("Invalid input. Please type 'Start' to begin the exam.")

# 2. Question Storage System

questions = [

"1. Choose the option nearest in meaning to the word in capital letters.\n"
"The principal's speech was very CONCISE.\n"
"A. Lengthy\nB. Brief\nC. Confusing\nD. Boring",

"2. Choose the correct option to complete the sentence:\n"
"Neither the teacher nor the students ____ ready for the test.\n"
"A. is\nB. are\nC. was\nD. be",

"3. The pH of a neutral solution at 25°C is\n"
"A. 1\nB. 14\nC. 7\nD. 0",

"4. Which of the following is an example of a covalent compound?\n"
"A. NaCl\nB. KBr\nC. H₂O\nD. MgO",

"5. The process by which a solid changes directly into gas is called\n"
"A. Evaporation\nB. Sublimation\nC. Condensation\nD. Melting",

"6. The unit of electric current is\n"
"A. Volt\nB. Ampere\nC. Ohm\nD. Watt",

"7. A body continues in its state of rest or uniform motion unless acted upon by an external force. This is\n"
"A. Newton's First Law\nB. Newton's Second Law\nC. Newton's Third Law\nD. Law of Gravitation",

"8. The speed of light in vacuum is approximately\n"
"A. 3 x 10⁸ m/s\nB. 3 x 10⁶ m/s\nC. 3 x 10⁴ m/s\nD. 3 x 10² m/s",

"9. The organelle responsible for energy production in the cell is\n"
"A. Ribosome\nB. Nucleus\nC. Mitochondrion\nD. Lysosome",

"10. Photosynthesis occurs mainly in the\n"
"A. Root\nB. Stem\nC. Chloroplast\nD. Xylem"
]

answers = ["b", "b", "c", "c", "b", "b", "a", "a", "c", "c"]


# 3. Question Loop System
score = 0
for i in range(len(questions)):
    
    while True:
        print(questions[i])

        student_answer = input("Your answer is: ").lower()

        if student_answer in ["a", "b", "c", "d"]:
            break
        else:
            print("Invalid input, re-enter!")
            
    if student_answer == answers[i]:
               
        score = score + 10 
                
                
# 4. Scoring and Result System
 
print ("Answers submitted successfully!")

print (f"Your score is: {score}/100 ")               
student_score = score
total_score = 100
   
percentage_score = (score/100) * 100

print (f"Your percentage score is: {percentage_score}%") 
if percentage_score >= 50:
    print(f"PASS")
else:
    print(f"FAIL")





