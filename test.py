a,b,c=5,10,15
a,b,c=c,a,b
print(a,b,c)
#2
print("py", "thon" , sep="")
print("3", "2", "1", sep="-" , end="Go!\n")
#3
print(9/3,9//2,-9//2,9%4)
#4
s="Consistency"
print(len(s),s[0],s[-1],s[3:7])
#5
print(bool("0"),bool(0.0),bool([0]),bool(None))
#6
print(int(7.99), int("12") +3, "12" +"3",float(4))
#7
count=0
def add():
    global count
    count += 5
add()
add()
print(count,type(count/2))