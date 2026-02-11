numbers=[5,2,2,2,2,1,5,7,4]
# numbers.pop()
# print(numbers)
# # print(numbers.index(5))
# print(50 in numbers)
# print(numbers.count(5))
# numbers.sort()
# print(numbers)
# numbers.reverse()
# print(numbers)
# numbers2=numbers.copy()
# numbers.append(100)
# print(numbers)
#
# print(numbers2)
i=[]
for number in numbers:
    if number not in i:
        i.append(number)
print(i)
