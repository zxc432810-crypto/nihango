years = int(input("請輸入年齡: "))
if years >= 18:
    print("可以看所有影片")
elif years < 18 and years >= 12:
    print("可以看限制級以外的影片")
elif years < 12 and years >= 6:
    print("可以看普遍級及保護級")
else:
    print("可以看普遍級")