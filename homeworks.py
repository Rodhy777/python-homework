# Write a Python program to enable users enter names and marks of
# students of the English subject, then add them to a list called “stdmarks”
# - Insert a new name and mark to the location “3”
# - Replace the third name with a new name
# - Find the all students who passed the module (everyone who’s mark is
# larger or equal to 50), then add them to another list that called
# “passedStudents”.
# - Finally, display all passed students with their marks.

stdmarks = []
for i in range(5):
    name = input("Enter the  name: ")
    mark = int(input("Enter the mark: "))
    stdmarks.append((name, mark))
name1 = input("Enter the new  name1: ")
mark1 = int(input("Enter the new mark1: "))
stdmarks.insert(2, (name1, mark1))
replace = input("Enter the new name to replace : ")
stdmarks[2] = (replace, stdmarks[2][1])
passedStudent = []
for student in stdmarks:
    if student[1] >= 50:
        passedStudent.append(student)
print("Passed Student:")
for s in passedStudent:
    print(f"{s[0]}: {s[1]}")

# Write a Python program that prompts the user to enter a positive
# integer and calculates the sum of its digits using a while loop.

number = int(input("Enter a positive integer: "))
sumofdigits = 0
while number > 0:
    digit = number % 10
    sumofdigits += digit
    number //= 10
print("Sum of digits:", sumofdigits)

# Write a Python program that calculates the factorial of a number
# provided by the user.

numb = int(input("Enter a positive integer: "))
factorial = 1
for i in range(1, numb + 1):
    factorial *= i
print("factorial:", factorial)

# Write a Python program that accepts three numbers from the user and
# prints the largest one.

number1 = int(input("Enter the first number: "))
number2 = int(input("Enter the second number: "))
number3 = int(input("Enter the third number: "))
largestnumber = max(number1, number2, number3)
print("The largestnumber is:", largestnumber)

# Write a Python program that calculates the sum of an N number,
# where N is provided by the user.

N = int(input("Enter a positive integer: "))
total = 0
for o in range(1, N + 1):
    total += o
print("The sum of the first", N, "numbers is:", total)

# Write a Python program that counts the number of digits in an integer
# entered by the user.

num = int(input("Enter an integer: "))
digitcount = 0
if num == 0:
    digitcount = 1
else:
    num = abs(num)
    while num > 0:
        num //= 10
        digitcount += 1
print("The number of digits is:", digitcount)


# Write a Python program that accept integer input from users and then
# store prime numbers in a tuple

def isprime(b):
    if b <= 1:
        return False
    for z in range(2, int(b ** 0.5) + 1):
        if b % z == 0:
            return False
    return True


primes = ()
for x in range(5):
    n = int(input("Enter a integer: "))
    if isprime(n):
        primes += (n,)
print("Prime numbers:", primes)

# Write a python program to accept names of employees, then store
# names in a list, then sort the list based on the alphabet.

employeenames = []
for a in range(7):
    na = input("Enter the employee: ")
    employeenames.append(na)
employeenames.sort()
print("Sorted employee:")
for na in employeenames:
    print(na)
