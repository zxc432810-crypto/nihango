income = int(input("請輸入今年收入淨額："))
if(income >= 2000000):
    income *= 0.3  
elif(income >= 1000000):
    income *= 0.21
elif(income >= 600000):
    income *= 0.13
elif(income >= 300000):
    income *= 0.06
else:
    income *= 0
print("付稅金額：",end="%.0f 元\n" % income)