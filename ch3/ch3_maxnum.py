a = int(input("請輸入 a 的值: "))
b = int(input("請輸入 b 的值: "))
c = int(input("請輸入 c 的值: "))
max_num = a
if b > max_num:
    if b > c:
        max_num = b
    elif c > b:
        max_num = c
    else:
        max_num = b
else:
    max_num = c
print("最大值為:", max_num)