'''class MyClass:
    hiddenVariable=0
    hiddenVariable  
    def add(self,increment):
        self.hiddenVariable+=increment
        print(self.hiddenVariable)
myObject=MyClass()
myObject.add(2)
myObject.add(5)
print(myObject.hiddenVariable)'''

'''class Test:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def __repr__(self):
        return"test a:%s b:%s"%(self.a,self.b)
    def __str__(self):
        return"from str methodof test;a is%s,"\
                    "b is%s"%(self.a,self.b)
t=Test(1234,5678)
print(t)
print([t])'''

'''class Polygon:
    def __init__(self,no_of_sides):
        self.n=no_of_sides
    def inputSides(self):
        self.sides=[float(input("enter side"+str(i+1)+":")) for i in range(self.n)]
    def dispsides(self):
        for i in range(self.n):
            print("Side",i+1,"is",self.sides[1])
class Triangle(Polygon):
    def __init__(self):
        Polygon.__init__(self,3)
    def findArea(self):
        a,b,c=self.sides
        s=(a+b+c)/2
        area=(s*(s-a)*(s-b)*(s-c))**0.5
        print('The area of the triamgle is %0.2f'%area)'''

'''class Bank:
    def getroi(self):
        return 10
class SBI(Bank):
    def getroi(self):
        return 7
class ICICI(Bank):
    def getroi(self):
        return 8
b1=Bank()
b2=SBI()
b3=ICICI()
print("Bank Rate of intrest:",b1.getroi());
print("SBI Rate of intresr:",b2.getroi());
print("ICICI RAte of intrest:",b3.getroi());'''

class Person:
    def __init__(self,no,name):
        self.Empno=no
        self.Ename=name
    def dispdata(self):
        print("Employee no",self.Empno)
        print("Employee Name",self.Ename)
calss Employee(Person):
    def callme(self):
        print("I can usee the attribute of person")
per=person(101,"Shahidha")
emp=employee(102,"santhosh")
print("Employee detils")
per.dispdata()
emp.dispdata()
