#計算複利本金
deposit = int(input("請輸入本金:"))
time = 1.02**6
deposit *= time
print("6年後本利和為:", int(deposit))