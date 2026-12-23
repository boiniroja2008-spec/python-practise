#Index the first and last characters of 'Consistency'.
s='consistency'
print(s[0])
print(s[-1])
#Get the 5th character (index 4) of 'Programming'.
s='programming'
print(s[4])
#Slice the first 4 characters of "Consistency
s='consistency'
print(s[0:4])
#Slice the last 3 characters of "Consistency".
s='consistency'
print(s[-3:])
#Slice everything except the last 2 characters of "consistency".
s='consistency'
print(s[:-2])
#Slice characters from index 2 to index 7 of "consistency".
s='consisency'
print(s[2:7])
#Get every 2nd character of "consistency".
s='consisency'
print(s[::2])
#Reverse "Python" using slicing.
x='python'
print(x[::-1])
#Check whether "Consistency" is a palindrome using slicing.
x = 'consistency'
print(x[::-1])
print(x == x[::-1])
#
x = "Hello"
print(x[0:100])
#extract the middle 3 characters of a 7-character string.
x='python3'
print(x[2:5])
#ind the position of @, then slice the string from the character after it.
email="user@email.com"
print(email.find('@'))
print(email[4:])
#Print every 3rd character of "abcdefghij".
x="abcdefghij"
print(x[::3])
#Reverse only the first 5 characters of a string.
x='trishika'
print(x[:5])
print(x[::-1])
x=(x[:5][::-1])+x[5:]
print(x)
#Extract the file extension from:
file="report.pdf"
print(file.rfind('.'))
#Slice a string using a negative start and negative stop.
x = "Programming"
print(x[-2:-6])
#Get the first half and second half of an even-length string.
x = "Python"
print(len(x)//2)
print(x[:3])
print(x[3:])
#Reverse a string in steps of 2 using slicing.
x='trishika'
print(x[::-2])
#Write a slice that extracts every character except the first and last.
x = "Programming"
print(x[1:10])