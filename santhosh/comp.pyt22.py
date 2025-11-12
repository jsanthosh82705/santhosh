'''num=open("comp.txt","w")
num.write("spice")
num.write("computer")
num.write("education")
num.close()

num=open("comp.txt","r")
x=num.readline()
print(x)
x=num.readline()
print(x)
num.close()'''

f=open("test.txt","w")
ch='y'
while(ch=='y'):
    txt=str(input("enter a string:"))
    f.write(txt)
    ch=str(input("continue[y/n]"))
f.close()
