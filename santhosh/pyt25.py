'''class sample:
    def fun(self):
        print("hello")
a=sample()
a.fun()'''
'''class MyClass:
    "This is my second class"
    a=10
    def func(self):
        print('hello')
print(MyClass.a)
print(MyClass.func)
print(MyClass.__doc__)'''

'''class sample:
    def fun(self):
        print("hello")
a=sample()
print("\n"*25)
a.fun()
input("wait....")'''

'''class sample:
    x=45
    def myfun(self):
        print(self.x)
ob1=sample()
ob2=sample()
ob1.myfun()
ob2.myfun()'''

class sample:
    '''Sample program'''
    x=45
    def fun(self,y):
        self.m=y
        print(self.m)
        print(self.x)
ob1=sample()
ob2=sample()
ob1.fun(37)
ob2.fun(89)
print(sample.__doc__)

