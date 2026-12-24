#Build 'Jello' from 'Hello' without modifying the original string.
x='hello'
x2='j'+(x[1:])
print(x2)
#Strip whitespace then uppercase a padded string in one chain.
x=" roja "
print(x.strip().upper())
#Concatenate first and last name with a space.
first_name="boini"
last_name="roja"
print(first_name + " " + last_name)
#Build a 30-character divider line of hyphens.
x='-'
print(x*30)
#Join ['red', 'green', 'blue'] with commas.
x=['red','green','blue']
print(','.join(x))
#build a CSV line from a list of field strings.
fields=['roja','18','hyderabad']
print(','.join(fields))
#Use += to build 'Python' from 'Py' and 'thon'.
x='py'
x+='thon'
print(x)
#Fix 'Score: ' + 90 using str() or an f-string.
score=90
print('Score: ' +str(score))    
#Build Asha is 25 in three ways
name = "Asha"
age = 25
# f-string
print(f"{name} is {age}")
# format()
print("{} is {}".format(name, age))
# % formatting
print("%s is %d" % (name, age))
#Format 3.14159 to 1 decimal place
x = 3.14159
print(f"{x:.1f}")
#Format 1000000 with commas
x = 1000000
print(f"{x:,}")