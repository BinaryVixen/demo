
"""price = 45
notebook  = 8
paid = 500
Bill_payment = 45 * 8
print("Before price: ",paid)
check = paid - Bill_payment
print("final price :",check) 

x = "Python "
y = "is "
z = "awesome "
print(x + y + z)
com = 10+5j
print(com.imag)
print(com.real)

a = True
b = False
print(a and b)
print(a or b) """
""" a = "hello"
b = 30
c = True
name1 = ["megha","namrta","unnati","avani","laxmi"]
name2 = ["megha","namrta","unnati","avani","laxmi"]
print(type(a))
print(type(b))
print(type(c))
print(type(name1))
print(type(name2))
print(name1 and name2)
set ={'a','b','c','c',1,2} #uniq no duplicate
print(type(set))
li = [1,2,'megha']
print(type(li))
tup =(1,2,'hello') """
""" a = 10
b =5
print(a & b)
#identity
x1 = 5
x2 = 5
msg = "hello"
print("hello" not in msg)

first = "I"
second = "Love"
third = "python"
fullName = " ".join((first , second , third))
print(fullName)

 """
""" lst = [1,5,3,4,2]
for i in lst:
    print("* "*i)
 """
""" def bargraph(n):
    r = max(n)
    c = len(n)

    for i in range(1, r + 1):
        for j in range(c):
            if r - n[j] >= i:
                print('  ', end='')
            else:
                print('* ', end='')
        print()

n = [2, 6, 4, 0, 5]
bargraph(n)
 """

class bike:
    def __init__(self,m,y,c):
        self.model = m;
        self.year = y
        self.color =c
    def speed(self):
        return "the bike is moving at 20 mph"
    def display(self):
        return f"this is a {self.year} {self.color} {self.model} bike"
    
bullet = bike("bullet",2026,"black")
print(bullet.speed())
print(bullet.display())

a = 10
print(a)