'''try:
    name=open("letter.txt","r")
    print(name.read())
    name.close()
except IOError:
    print("letter .txt is not valid file")'''

class negativevalueError(exception):
    pass
class zerovalueError(exception):
    pass
while true:
    try:
        n=int(input('entre a number'))
        if n>0:
              print("a valid number no error")
              break
            elif n==0:
                raise zero valueError
            elif n<o:
                raise Negative valueError
                
                
