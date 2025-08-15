#!/usr/bin/env python

for val in range(50):
    print(" ",end = "")
    if val < 10:
        print(" ", end = "")
    print(val, end = "")

    if val % 10 == 9:
        print() 