'''import array as arr
a=arr.array('d',[1.1,3.5,4.5])
print(a)'''
'''import array as arr
a=arr.array('i',[2,4,6,8])
print("first element:",a[0])
print("secon element:",a[1])
print("third element:",a[-1])'''
'''import array as arr
numbers_list=[2,5,62,5,42,52,48,5]
numbers_array=arr.array('i', numbers_list)
print(numbers_array[2:5])
print(numbers_array[:-5])
print(numbers_array[5:1])
print(numbers_array[:])'''
'''import array as arr
numbers=arr.array('i',[1,2,3,4,5,7,10])
numbers[0]=0
print(numbers)
numbers[2:5]=arr.array('i',[4,6,8])
print(numbers)'''
'''import array as arr
numbers=arr.array('i',[1,2,3])
numbers.append(4)
print(numbers)
numbers.extend([5,6,7])
print(numbers)'''
''''import array as arr
odd=arr.array('i',[1,3,5])
even=arr.array('i',[2,4,6])
numbers=arr.array('i')
numbers=odd+even
print(numbers)'''
'''import array as arr
number=arr.array('i',[1,2,3,3,4])
del number[2]
print(number)
del number
print(number)'''
'''import array as arr
numbers=arr.array('i',[10,11,12,12,13])
numbers.remove(12)
print(numbers)
print(numbers.pop(2))
print(numbers)'''
