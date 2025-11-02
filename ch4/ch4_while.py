total = i = 1
n = int(input("請輸入正整數:"))
while i<=n:
    total *= i
    i+=1
print("%d的階乘為:%d"%(n,total))

count = 0
i = 5
while n // i > 0:
    count += n // i
    i *= 5
print("%d! 的結尾有 %d 個 0" % (n, count))