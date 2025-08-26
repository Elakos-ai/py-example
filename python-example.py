# Task 1: Check if a number is divisible by 5
num = int(input("Enter a number: "))
if num % 5 == 0:
    print("Divisible by 5")
else:
    print("Not divisible by 5")


# Task 2: Find the largest of three numbers
a, b, c = map(int,input("Enter three numbers: ").split())
print("The largest number is:", max(a, b, c))


# Task 3: Simple calculator
x,y = map(int,input("Enter two numbers: ").split())
op = input("Enter operation (+, -, *, /): ")

if op == "+":
    print("Result:", x + y)
elif op == "-":
    print("Result:", x - y)
elif op == "*":
    print("Result:", x * y)
elif op == "/":
    if y != 0:
        print("Result:", x / y)
    else:
        print("Error: Division by zero")
else:
    print("Invalid operation")


# Task 4: Sum of numbers from 1 to N
N = int(input("Enter a number N: "))
total = sum(range(1, N + 1))
print("The sum from 1 to", N, "is:", total)


# Task 5: Factorial of a number
n = int(input("Enter a number to find factorial: "))
factorial = 1
for i in range(1, n + 1):
    factorial *= i
print("Factorial of", n, "is:", factorial)
