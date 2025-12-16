# fibonacci.py
# Recursive functions - from exam 1
#
# Prasanna Madabushi
#
# 6.189 - Intro to Python

def fibonacci(x):
    "This function returns the Fibonacci number F(x)"        
    if x < 1:
        return 0
    elif x == 1:
        return 1
    else:
        return fibonacci(x-1) + fibonacci(x-2)

print("I will print the Fibonacci Sequence up to the given number.")
somenumber = int(input("Enter a number: "))

for i in range(somenumber+1):
    print(str(i) + " : " + str(fibonacci(i)))
