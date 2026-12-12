import time

print("=== Timer ===")

amount = input("Enter the time in second: ")


for i in range(10,-1,-1):
    seconds = i % 60
    minutes = (i // 60) % 60
    hours = (i // 3600)
    print(f"{hours:02}:{minutes:02}:{seconds:02}")
    time.sleep(1)

print("TIME'S UP")