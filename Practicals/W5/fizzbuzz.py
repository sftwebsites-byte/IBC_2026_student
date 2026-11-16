#!/usr/bin/env python3
# I include 100 by making the exclusive upper limit 101.
for number in range(1, 101):
    # I check both divisors first so multiples of 15 get the combined word.
    if number % 3 == 0 and number % 5 == 0:
        print("fizzbuzz")
    elif number % 3 == 0:
        print("fizz")
    elif number % 5 == 0:
        print("buzz")
    else:
        print(number)
