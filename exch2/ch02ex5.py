#!/usr/bin/env python

numbers = input("please enter some numbers separated by spaces: ")

for num in numbers.split():
    if not num.isnumeric():
        continue
    if int(num) > 0:
     print(num)