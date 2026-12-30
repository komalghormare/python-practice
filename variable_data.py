# Take name and age as input and print: Hello Komal, you are 19 years old

name = input("Enter your name: ")
age = input("Enter your age: ")
print("Hello, " + name + "! You are " + age + " years old.")


# Take 2 numbers as input and print their sum

num1 = int(input("Enter a number: "))
num2 = int(input("Enter another number: "))
sum = num1 + num2
print("The sum of " + str(num1) + " and " + str(num2) + " is " + str(sum) + ".")


# Take a number as input and print its square and cube

num = int(input("Enter a number: "))
square = num ** 2
print("The square of " + str(num) + " is " + str(square) + ".")
cube = num ** 3
print("The cube of " + str(num) + " is " + str(cube) + ".")


# Take length and breadth of a rectangle as input and print its area and perimeter

length = float(input("Enter the length of the rectangle: "))
breadth = float(input("Enter the breadth of the rectangle: "))
area = length * breadth
print("The area of the rectangle is " + str(area) + ".")
perimeter = 2 * (length + breadth)
print("The perimeter of the rectangle is " + str(perimeter) + ".")


# Take marks for three subjects as input and print total, average, and percentage

mark1 = int(input("Enter marks for subject 1: "))
mark2 = int(input("Enter marks for subject 2: "))
mark3 = int(input("Enter marks for subject 3: "))
total_marks = mark1 + mark2 + mark3
average_marks = total_marks / 3
print("The total marks are " + str(total_marks) + ".")
print("The average marks are " + str(average_marks) + ".")
percentage = (total_marks / 300) * 100
print("The percentage is " + str(percentage) + "%.")


