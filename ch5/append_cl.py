moneys = []
total = money = 0
for i in range(1, 8):
    money = int(input("請輸入第" + str(i) + "天的存款:"))
    moneys .append(money)
for money in moneys:
    total += money
print("存款總額%d 元" % (total))