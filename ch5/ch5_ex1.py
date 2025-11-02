numbers =[21,4,35,1,8,7,3,6,9]
even_numbers =[]
for number in numbers:
    if (number % 2 ==0):
        even_numbers.append(number)
print('偶數串列：')
print(sorted(even_numbers))