from math import *
# # lesson 1
# print("hello world")

# # lesson 2
# print("   /|")
# print("  / |")
# print(" /  |")
# print("/___|")

# # lesson 3
# phrase = "Giraffe Academy"
# print(phrase)

# # lesson 4
# # numbers
# print(round(3.7))
# print(max(4,6,5))
# print(floor(3.7))
# print(ceil(3.7))
# print(pow(2,3))
# print(sqrt(36))

# # lesson 5
# name = input("Enter your name: ")
# age = input("Enter your age:")
# print("Hello " + name +"! You are " + age +".")

# # lesson 6
# num1 = input("enter a number: ")
# num2 = input("enter a second number: ")
# result = float(num1) + float(num2)
# print(result)

# # lesson 7
# dougs = ["Doug", "doug", "DOUG", "dOUG", "DoUg"]
# print(dougs[0])
# print(dougs[1:])
# print(dougs[1:3])
# print(dougs[2])
# print(dougs[-1])

# # lesson 8 lists
# lucky_numbers = [4, 55, 19, 99, 8, 16, 23, 42]
# friends = ["Doug", "Melvin",  "Melvin", "Austin", "Melvin", "Scooter", "Peanut"]
# # friends.extend(lucky_numbers)
# friends.append("Kevin")
# friends.insert(1, "Martin")
# friends.remove("Doug")
# # friends.clear()
# # friends.pop()
# friends.sort()
# lucky_numbers.sort()
# lucky_numbers.reverse()
# friends2 = friends.copy()
# print(friends.count("Melvin"))
# print(friends)
# print(lucky_numbers)
# print(friends2)

# # lesson 9 tuples
# # way to store multiple types of information
# # immutable
# coordinates = (4, 5)
# coordinates2 = [(7,8), (8,10), (4, 5)]
# # coordinates[1] = 10
# print(coordinates[1])
# print(coordinates2[1][1])

# # lesson 10 functions
# def say_hi(name):
#     print("Hello " + name)
# # print("Top")
# say_hi("Jamie")
# say_hi("Jimbob")
# # print("Bottom")

# # lesson 11 return
# def cube(num):
#     return num*num*num

# result = cube(3)
# print(result)

# # lesson 12 if else
# is_blue = False
# is_smol = True

# if is_blue and is_smol:
#     print("You are a blue and smol")
# elif is_blue and not is_smol:
#     print("You are a blue and big")
# elif is_smol and not is_blue:
#     print("You are a smol and not blue")
# else:
#     print("You are not blue or smol")

# # lesson 13 if comparisons
# def max_nim(num1, num2, num3):
#     if num1 >= num2 and num1 >= num3:
#         return num1
#     elif num2 >= num1 and num2 >= num3:
#         return num2
#     else:
#         return num2
# print(max_nim(3,4,5))
# print(max_nim(33,444,500))
# print(max_nim(3333,444,500))

# # lesson 14 better calc
# num1 = float(input("Enter first number: "))
# property = input("Enter mathimatical property to use; Multiplication, Division, Addition, or Subtraction: ")
# num2 = float(input("Enter second number: "))
# if property == "Multiplication":
#     print(num1 * num2)
# elif property == "Division":
#     print(num1 / num2)
# elif property == "Addition":
#     print(num1 + num2)
# elif property == "Subtraction":
#     print(num1 - num2)
# else:
#     print("Enter valid property")

# # lesson 15 dictionaries - key vaalue pairs (object)
# month_conversions = {
#     "Jan": "January",
#     "Feb": "February",
#     "Mar": "March",
#     "Apr": "April",
#     "May": "May",
#     "Jun": "June",
#     "Jul": "July",
#     "Aug": "August",
#     "Sep": "September",
#     "Oct": "October",
#     "Nov": "November",
#     "Dec": "December"
# }

# print(month_conversions["Apr"])
# print(month_conversions["Nov"])
# print(month_conversions.get("Dec"))
# print(month_conversions.get("Blu", "Not a valid key"))
# print(month_conversions.get(1, "Not a valid key"))

# # lesson 16 while loops
# int = 0
# # while condition/gaurd
# while int <= 10:
#     print(int)
#     int += 1

# print(int)
# print("Loop complete")

# # lesson 17 guessing game while loop
# secret_word = "giraffe"
# guess = ""
# guesses = 0
# guess_limit = 3
# out_of_guesses = False

# while guess != secret_word and not(out_of_guesses):
#     if guesses < guess_limit:
#         guess = input("What animal am I thinking of? ")
#         guesses += 1
#     else:
#         out_of_guesses = True

# if out_of_guesses:
#     print("You are out of guesses. The answer was giraffe")
# else:
#     print("That is correct")

# # lesson 18 for loops
# # for in 
# letters = ["a", "b", "c"]

# for letter in "giraffe":
#     print(letter)

# for letter in letters:
#     print(letter)

# for index in range(3,10):
#     print(index)

# print(len(letters))

# for index in range(len(letters)):
#     print(letters[index])

# for index in range(5):
#     if index == 0:
#         print("first iteration")
#     else:
#         print("not first")

# lesson 19 exponent
print(2**4)

def raise_to_power(base_num, pow_num):
    result = 1
    for index in range(pow_num):
        result *= base_num
    return result
    # return base_num ** pow_num

print(raise_to_power(2,3))