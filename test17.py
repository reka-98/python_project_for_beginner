"""
=== QUIZ GAME PRACTICE ===

list -> iteration, append, changeable and removable
tuple -> iteration

"""

questions = ("QUESTION 1", "QUESTION 2", "QUESTION 3","QUESTION 4")

choices = (("A.","B.","C.","D."),
           ("A.","B.","C.","D."),
           ("A.","B.","C.","D."),
           ("A.","B.","C.","D."))

correct_answers = ("A","D","B","A")

your_answer = []

scores = 0

for i in range(len(questions)):
    print(questions[i], end=": ")
    print()
    for j in range(len(choices[i])):
        print(choices[i][j], end=" ")
    print()
    answer = input("Enter your answer(A,B,C,D): ")
    your_answer.append(answer)
    if answer.lower() == correct_answers[i].lower():
        print("Correct !!")
        scores += 1
    else:
        print("Wrong !!")
        print(f"the correct answer is: {correct_answers[i]}")


print("----------------------------")
print("          RESULTS           ")
print("----------------------------")

print("the right answers are:", end=" ")
for i in range(len(correct_answers)):
    print(correct_answers[i], end=" ")
print()
print("your answers are:", end=" ")
for i in range(len(your_answer)):
    print(your_answer[i],end=" ")
print()
print(f"total scores are: {scores}")