n = int(input("請輸入正整數："))
for i in range(1, n+1):
    for j in range(1,i+1):
        print(j, end="")
    print()  # 換行