#print your name and city on two separate lines.
print("roja")
print("hyderabad")
#Rewrite these three semicolon-separated statements as three separate lines.
name = "Roja"; age = 18; city = "Hyderabad"
print("name")
print("age")
print("city")
#Write this arithmetic expression across two lines in two different ways.
total = 10 + 20 + 30 + 40 + 50
print(total)
#Method 1 – Backslash (\)
total = 10 + 20 + \
 30 + 40 + 50
print(total)
#Method 2: Parentheses (())
total = (10 + 20 +
30 + 40 + 50)
print(total)
#Write an if block.
a=10>3
if a:
    print("10 is bigger")
print("program complete")
#Show that Python is case-sensitive.
age=25
Age=35
print(age)
print(Age)
#Create a multi-line list.
fruits=["apple",
        "banana",
        "mango"]
print(fruits)
#Print three values separated by hyphens using sep
print("apple","banana","mango",sep="-")
#Print Loading... followed by done on the same line using end.
print("loading....", end="")
print("done")
#Print a date as 2024/01/15 using sep.
print("2024","02","14", sep="/")
#Use \n to print a two-line address using just one print() statement.
print("apple\nbannana")
#Print a name and score in aligned columns using \t.
print("roja\t100")
#Print a Windows file path with literal backslashes.
print("c:\\users\\Roja\\Documents")
#Print a sentence containing double quotes.
print('she said "hello"')
#Build a sentence using an f-string with your name and age.
name="roja"
age=18
print(f"{name} is {age}")
#use name and age inside print() with commas.
print(name, "is", age)
#Build the same sentence using + and str().
print(name + " is " +str(age))
#Print Age: 25 using comma-separated values.
Age=25
print("Age: ", str(25))
#Print pi rounded to 2 decimal places using an f-string.
pi = 3.14357
print(f"{pi:.2f}")
#Print 1250000 with thousands separators.
n = 1250000
print(f"{n:,}")
#Print 0.256 as a percentage with one decimal place.
x=0.265
print(f"{x:.1%}")
#Print an empty line between two messages.
print("hello")
print()
print("world")
#Print this 3 × 3 star pattern using a single print() statement:
print("***\n***\n***")
# Create variables for your name, age, height, and student status.
name="roja"
age=18
height=5.2
is_student=True
print(name)
print(age)
print(height)
print(is_student)
#Can you change the value of a variable after creating it?
age = 18
age = 19
print(age)
#Assign 1, 2, 3 to x, y, z in one line 
a,b,c=1,2,3
print(a,b,c)
#Assign the value 0 to three variables in one line
a=b=c=0
print(a,b,c)
#Swap two variables without a temp variable
a=2
b=3
a,b=b,a
print(a,b)
#Unpack a 2-element list into two variables
a, b = [10, 20]
print(a, b)
#Unpack a 3-item list of fruits into three names
a,b,c=["appple","mango","kiwi"]
print(a,b,c)
#Assign name and age together from two values 
name,age="roja",18
print(name,age)
#Print a sentence mixing text and two variables via f-string
name="roja"
age=18
print(f"my name is {name} and i am {age}")
#Create an int, a float, and a complex number; print each type
print(type(9))
print(type(33.6))
print(type(3+6j))
#Show that Python ints have no overflow (2**100).
print(2 ** 100)
#Use underscores directly inside the number.
number=123_123_123
print(number)
#Predict 7/2, 7//2, 7%2, 7**2.
print(7/2)
print(7//2)
print(7%2)
print(7**2)
#Check if a number is even using %.
print(10 % 2 == 0)
#Use .real and .imag.
n = 2+3j
print(n.real)
print(n.imag)
#Write a 3-line string using triple quotes.
text = """Hello
I am Roja
I live in Hyderabad"""
print(text)
#index the first and last character of a string
name = "Python"
print(name[0])
print(name[-1])
#Slice the first three characters of 'Python'.
x="python"
print(x[0:3])
#Slice the first three characters of 'Python'.
x="python"
print(x[::-1])
#split 'a,b,c' on commas.
x="a,b,c"
print(x.split(","))
#Write four comparisons using these operators and check whether the result is True or False.
a = 10 > 5
b = 4 < 2
c = 5 == 5
d = 7 != 3
print(a)
print(b)
print(c)
print(d)
#Count the True values in a list using sum().
x=[True,False,True]
print(sum(x))
#Create a None variable and test it using is None.
x=None
print(x is None)
#Show a function with no return statement gives None.
def my_function():
    print(5)
my_function()
#Compute the average of three test scores and print it with 2 decimal places.
a = 2
b = 3
c = 5
total = a + b + c
average = total / 3
print(f"Average: {average:.2f}")
#Create a list of three fruits and print the first fruit.
x = ["orange", "apple", "kiwi"]
print(x[0])
#Create a tuple containing two coordinates and show that it cannot be changed.
coordinates = (10, 20)
print(coordinates)
print(coordinates[0])