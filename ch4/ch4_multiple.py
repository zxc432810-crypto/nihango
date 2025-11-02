#for i in range(1, 6):
#    if (i == 6):
#        break
#    print(i, end=",")

a = int(input("Please enter the value of a: "))
b = int(input("Please enter the value of b: "))
maxno = a * b
for i in range(1, maxno + 1):
    if (i % a == 0) and (i % b == 0):
        break
print("The least common multiple of %d and %d is %d." % (a, b, i))

