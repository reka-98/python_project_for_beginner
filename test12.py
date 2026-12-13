import time

time_limit = 5

print("you have 5 second for answering each question")

start = time.time()
name = input("Enter your name: ")
end = time.time() - start

print(f"{end:.2f} sec you succeed" if end < time_limit else f"{end:.2f} sec you fail")


