a = float(input("請輸入a："))
b = float(input("請輸入b："))
print("a =", a, ", b =", b)
op = input("請輸入要執行的運算 (+、-、*、/)：")
if (op == '+'):
    print('a + b = ', a + b)
elif (op == '-'):
    print('a - b = ', a - b)
elif (op == '*'):
    print('a * b = ', a * b)
elif (op == '/'):
    if b != 0:
        print('a / b = ', a / b)
    else:
        print('除數不能為零')
else:
    print("無法執行運算!")