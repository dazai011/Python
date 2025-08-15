#!/usr/bin/env python

num1 = int(input("enter num 1: "))
num2 = int(input("enter num 2: "))

if num1 < num2:
    print("The largest num is {0}".format(num2))
elif num2 < num1: 
    print("The largest num is {0}".format(num1))
else:
    print("Both are eqaul")