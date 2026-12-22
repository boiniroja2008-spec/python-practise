#Write 200 in binary, octal, and hexadecimal using Python's built-in functions.
print(bin(200))
print(oct(200))
print(hex(200))
#Write Python code to round 3.14159 to 3 decimal places.
x=3.14159
print(round(x))
#Round 2500 to the nearest thousand using Python's round() function.
x=2500
print(round(x,-3))
#Write a safe way to compare two floating-point numbers using:
a=34.6
b=45.1
print(abs(a-b)<1e-9)
#divmod
print(divmod(29,4))
#Find the maximum and minimum values in this list without sorting.
numbers = [4, 9, 1, 7]
print(max(numbers))
print(min(numbers))
#Find the absolute difference between -8 and 5.
a=-8
b=5
print(abs(a-b))
#Find the sum of numbers from 1 to 100 using:
print(sum(range(1, 101)))
#Cast 9.99 to an integer and explain the result.
x=int(9.99)
print(x)
#Cast -9.99 to an integer and explain the result.
x=int(-9.99)
print(x)
#Cast the string '17' to an integer.
x='17'
print(int(x))
#Convert the string '17.0' into an integer.
x=float('17.0')
print(int(x))
#Cast True and False to integers.
print(int(True))
print(int(False))
#onvert the binary string '101' into a decimal integer using int().
x=int('101',2)
print(str(x))
#Convert the hexadecimal string 'ff' into a decimal integer using int().
x=int('ff',16)
print(x)
#Convert the number 7 into:A float,A string
x=7
print(float(x))
print(str(x))
#Cast the list [1, 2, 3] to a string.
list=[1,2,3]
print(str(list))
#Cast 3.999999 to:An integer using int(),A rounded number using round().
x=3.999999
print(int(x))
print(round(x))