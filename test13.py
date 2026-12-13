import random

print("=== Guess_Number ===")

number = random.randint(1,10)

print("Guess number between 1-10")
print("you have 10 attempt")
attempt = 10
effort = 1
print(f"attempt 1 enter your number:", end=" ")
while True:
    my_input = int(input())
    if number == my_input:
        print("Winner !!")
        break
    elif number > my_input:
        print("Higher")
    else:
        print("Lower")
    attempt -= 1
    effort += 1
    if attempt == 0:
        print("credit is not enough")
        break
    print(f"attempt {effort} Try again:", end=" ")