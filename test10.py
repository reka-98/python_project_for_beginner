email = input("Enter your email: ")

my_index = email.index("@")

user_name = email[:my_index]
domain = email[my_index:len(email)]

print(f"user_name is |{user_name:10}| and domain is |{domain:<15}|")

