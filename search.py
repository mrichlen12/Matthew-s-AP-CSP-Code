#Matthew_Richlen
#Search
import random


#Functions
def secret_number():
        global secret
        secret = random.randint(1,100)
def random_num():
    global secret
    n=1
    print("-Starting Linear Search Bot-")
    for n in range(1,1000000):
        guess = n
        print(f"Is it {n}?")
        if guess == secret:
            print(f"I found the secret number it was {secret} and I guessed {n} times")
            break
        else:
            continue
def binary_search(x):
    secret_number = random.randint(1,x)
    found = False
    low = 1
    high = x
    print("-Starting Binary Search Bot-")
    attempts = 0
    while found == False:
        mid = (low + high) // 2
        if secret_number == high:
            print(f"The Secret Number is: {high}")
            attempts = attempts + 1
            found = True
        elif secret_number == low:
            print(f"The Secret Number is: {low}")
            attempts = attempts + 1
            found = True
        elif secret_number < mid:
            high = mid - 1
            attempts = attempts + 1
        elif secret_number > mid:
            low = mid + 1
            attempts = attempts + 1
        elif secret_number == mid:
            print(f"The Secret Number is: {mid}")
            attempts = attempts + 1
            found = True
    print(f"It took me {attempts} attempts")

binary_search(100000000)
