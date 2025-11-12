'''tfile=open("comp.txt","w")
tfile.write("ABC")
tfile.write("computer")
tfile.write("education")
tfile.close()

tfile=open("comp.txt","r")
x=tfile.readline()
print(x)'''

'''f=open("test.txt","w")
ch='y'
while(ch=='y'):
    txt=str(input("enter a sting:"))
    f.write(txt)
    ch=str(input("continue[y/n]"))
f.close()'''

import pickle
file1=open("Student.dat","wb")
course1={9001:["sudha","HDCA",4000],9002:["shahidha","DMO",9000]}
pickle.dump(course1,file1)
file1.close()
file1=open("Student.dat","rb")
course1=dict(pickle.load(file1))
r=int(input("enterenrolment no:"))
for regno,cc in course1.items():
    if regno==r:
        flag=True
        while flag:
            print("studentredno",regno)
            print("student name",cc[0])
            print("enter course",cc[1])
            print("balance fee",cc[2])
            amt=int(input("enter amount"))
            if amt>int(cc[2]):
                  print("amountis more than due..please enter less amount")
                  continue
            else:
                  course1[regno]=[cc[0],cc[1],cc[2]-amt]
                  flag=False
                  break
print(course1)
file1.close()
        
