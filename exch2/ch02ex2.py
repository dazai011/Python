#!/usr/bin/env python

#write a program to prompts lucky num, the program should print out the message if the num entered is not a interger


response = input("Please enter a num: ")
if not response.isnumeric():
    print("The number is not int")
else:
    print("your number has {0} digits.".format(len(response)))