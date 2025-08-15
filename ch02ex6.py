#!/usr/bin/env python

start = int(input("enter the start num: "))
end = int(input("enter the end num: "))
step = int(input("enter the step num: "))

if step > 0 and start > end:
    print("cannot increment form larger num to lower num")

elif step < 0 and start < end:
    print("cannot incrementlow num to higher num")

elif step == 0:
    print("zero makes us stuck")
else:
    for x in range(start, end + int(step / abs(step)), step):
        print(x)