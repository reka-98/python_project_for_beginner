import random as r
import string

chars = " " + string.punctuation + string.ascii_letters + string.digits
random_key = list(chars)

r.shuffle(random_key)

name = input("Enter your name: ")

for i in range(len(name)):
    index = chars.index(name[i])
    print(random_key[index], end="")


