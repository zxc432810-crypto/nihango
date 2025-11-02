money = int(input("請輸入消費金額: "))
if money >= 10000:
    if money >= 100000:
        money *= 0.8
    elif money >= 50000:
        money *= 0.85
    elif money >= 30000:
        money *= 0.9
    else:
        money *= 0.95
else:
    money
print("最後金額為:", int(money), "元")