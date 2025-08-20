# Write python script to take no of arguments as input from the user. Then read the arguments from the standard input. Print
# read arguments on output.

# name = input("Enter your name -> ")
# print

# Write python script to take one integer argument and then print as follows:
#  - If Value >0 and Value < 10 — Small
#  - If Value > 10 and Value <100 — Medium
#  - If Value <1000 — Large
#  - If Value > 1000 — Invalid

# num = int(input("Enter a number -> "))
# if num > 0 and num < 10:
#     print("Small")
# elif num > 10 and num < 100:
#     print("Medium")
# elif num < 1000:
#     print("Large")
# elif num > 1000:
#     print("Invalid")

# Write a function to find larger of three numbers.
# n1, n2, n3 = map(int, input("Enter three numbers -> ").split())
# if n1 > n2 and n1 > n3:
#     print(f"{n1} is largest number")
# elif n2 > n3:
#     print(f"{n2} is largest number")
# else:
#     print(f"{n3} is largest number")

# Write a program to take two numbers as input parameter and then ask for the arithmetic parameter to be performed.
# >>> “Enter Two numbers”
# 10 45
# >>>“Operations to perform “
# +
# >>> 55

# n1, n2 = map(int, input("Enter two number -> ").split())
# ops = input("Enter ops -> ")
#
# if ops == "+":
#     print(n1 + n2)
# elif ops == "-":
#     print(n1 - n2)
# elif ops == "*":
#     print(n1 * n2)
# elif ops == "/":
#     print(n1 / n2)
# elif ops == "%":
#     print(n1 % n2)
# elif ops == "//":
#     print(n1 // n2)
# else:
#     print("Invalid ops")

# Write a program to take two integers as input. Print those two integers as output and then call a function to swap those two
# integers.
# - Write function for each possible way to swap two integers

# n1, n2 = map(int, input("Enter two number -> ").split())
# print(f"n1 is {n1}")
# print(f"n2 is {n2}")
#
# temp = n2
# n2 = n1
# n1 = temp
#
# print(f"n1 is {n1}")
# print(f"n2 is {n2}")


# Write a python function which counts the frequency of given character in a given string.
# s = input("Enter a string -> ")
# dic = {}
# for i in s:
#     if i in dic:
#         dic[i] += 1
#     else:
#         dic[i] = 1
# print(dic)

# Write a Python program to get a string made of the first 2 and the last 2 chars from a given a string.
# If the string length is less than 2, return "Empty String"

# s = input("Enter a string -> ")
# final = s[0:2] + s[-2:]
# if len(final) < 2:
#     print("Empty String")
# else:
#     print(final)

# Write a Python function to insert a string in the middle of a string. For odd length of string, remove the middle character
# and replace with given string.

# def insert_middle(base, s):
#     length = len(base)
#     m = length // 2
#
#     if length % 2 == 0:
#         print(base[:m] + s + base[m:])
#     else:
#         print(base[:m] + s + base[m + 1:])
#
# insert_middle("abcde","om")

# Write a program a function for ATM machine which takes amount as input and output should be number of notes of each
# denomination. The ATM has notes in following denomination : 2000, 500, 100. Note that the ATM machine rarely gives all
# notes of a single amount. If you enter 4000, it will give 1 2000rs, 3 500rs and 5 100rs notes for even distribution.


# def atm_nots(amount):
#     if amount % 100 != 0:
#         print("Invalid Amount")
#         return
#     nots = {
#         "2000" : 0,
#         "500" : 0,
#         "100" : 0,
#     }
#     note = [2000, 500, 100]
#     idx = 0
#     while amount > 0:
#         cur_note = note[idx % 3]
#         if amount >= cur_note:
#             amount -= cur_note
#             nots[f'{cur_note}'] += 1
#         else:
#             idx += 1
#             continue
#         idx += 1
#     print(nots)
#
# amount = 12600
# atm_nots(amount)

# Read a sentence from the standard input. Find out how many times each word appear in given string

# s = "what is your name. and how is you in you"
# dic = {}
# for i in s.split():
#     if i in dic:
#         dic[i] += 1
#     else:
#         dic[i] = 1
# print(dic)

# Saurabh needs to withdraw X Rs. from an ATM. The transaction will succeed only if X is an odd number, and Saurabh's account balance has
# enough cash to perform the withdrawal transaction (including bank charges). For each successful withdrawal the bank charges 10.50 Rs.
# Calculate Saurabh's account balance after an attempted transaction.
# Input:
# - Saurabh's initial account balance
# - Withdrawal amount
# Output
# - Amount present in Saurabh's account after withdrawal.
# - Error message, if the withdrawal did not match transaction criteria.

# amount = 5000
# withdraw_amount = 1501
#
# def atm(amount, withdraw_amount):
#     if withdraw_amount % 2 == 1:
#         print(f"Amount present in Saurabh's account after withdrawal - > {amount - withdraw_amount - 10.50}")
#     else:
#         print(f"Amount present in Saurabh's account after withdrawal - > {amount - 10.50}")
#
# atm(amount, withdraw_amount)


# 2) Write a program to take size of the list as input. Then read the integer values and store these details into list.

# length = int(input("Enter the length of list -> "))
# list = []
#
# for i in range(length):
#     item = input(f"Enter the {i + 1} item - >")
#     list.append(item)
# print(list)

# 3) Write a program that takes Student's name and their marks in 3 subjects as input. Print each student's total marks as output.
# class Student:
#     def __init__(self, name, math, physics, chemistry):
#         self.name = name
#         self.math = math
#         self.physics = physics
#         self.chemistry = chemistry
#
#     def __str__(self):
#         return f"{self.name} marks math -> {self.math} physics -> {self.physics} chemistry -> {self.chemistry}"
#
#
# name, math, physics, chemistry = input("Enter info -> ").split()
# s1 = Student(name, math, physics, chemistry)
# print(s1)


# Write a program that takes the input from the user (i.e., N). Create the generator function that takes this input as an argument and returns
# numbers from 1 to N.
# Output:
# - Using the generator function, print the numbers from 1 to N.

# print([i * 2 for i in range(1,11)])
#
# def n_genrate(n):
#     for i in range(1,10):
#         yield i
#
# for num in n_genrate(10):
#     print(num)

# 9) Write a program to input 2 strings, and merge the reversed strings separated with $.
# Sample strings : abcd wxyz
# Output string: dcba$zyxw
# s1 = "abcd"
# s2 = "wxyz"
# print(s1[::-1] + "$" + s2[::-1])


# 8) Write a program to make a new string from a given string in which the xth character should be replaced with yth character, where x,y and
# string should be taken as input from user. (x,y should be less than length of string)
# Input String: Helper
# x= 2
# y= 4
# # Output: Helper
# s = "Helper"
# li = list(s)
# li[x] = s[y]
# new_String = "".join(li)
# print(new_String)


# 7) Write a Python program to input a list of non-empty tuples, sort it in increasing order by the last element in each tuple.
# Sample List : [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]
# Expected Result : [(2, 1), (1, 2), (2, 3), (4, 4), (2, 5)]
# li = [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]
# ans = li.sort(key = lambda i:i[1])
# print(li)

# 6) Create a program to take student information as input. Student will have First Name, Last Name, Roll No. Write a function to sort the list
# based on given input parameter.
# Input Parameters can be: ‘By First Name’ or ‘Last Name’ or ‘Roll No’.
# Define Student class
# class Student:
#     def __init__(self, first_name, last_name, roll_no):
#         self.first_name = first_name
#         self.last_name = last_name
#         self.roll_no = roll_no
#
#     def __str__(self):
#         return f"{self.first_name} {self.last_name}, Roll No: {self.roll_no}"
#
# def sort_students(students, sort_by):
#     if sort_by == 'By First Name':
#         students.sort(key=lambda s: s.first_name)
#     elif sort_by == 'By Last Name':
#         students.sort(key=lambda s: s.last_name)
#     elif sort_by == 'By Roll No':
#         students.sort(key=lambda s: s.roll_no)
#     else:
#         print("Invalid sort parameter")
#
# n = int(input("Enter number of students: "))
# students_list = []
#
# for _ in range(n):
#     first_name = input("Enter First Name: ")
#     last_name = input("Enter Last Name: ")
#     roll_no = int(input("Enter Roll No: "))
#     students_list.append(Student(first_name, last_name, roll_no))
#
# sort_param = input("Sort by ('By First Name', 'By Last Name', 'By Roll No'): ")
#
# sort_students(students_list, sort_param)
#
# for student in students_list:
#     print(student)


