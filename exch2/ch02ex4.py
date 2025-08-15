#!/usr/bin/env python

num1 = int(input("Enter no1: "))
num2 = int(input("Enter no2: "))

if num1 > num2:
    x = num1
    num1 = num2
    num2 = x

temp = 0
for i in range(num1 ,num2+1):
    temp += i

print("The sum of num btw {0} and {1} is {2}".format(num1,num2,temp))