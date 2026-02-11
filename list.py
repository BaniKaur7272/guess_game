names=['john','bani','jim','mary','mosh']
names.sort()
print(names)
print(names[0:4])
numbers=[1,2,3,4,5,77,34,99,1023,134,2426457]
max=numbers[0]
for i in numbers:
    if i>max:
        max=i
print(max)