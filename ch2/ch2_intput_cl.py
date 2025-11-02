salary = int(input("請輸入薪資金額:"))
bonus = int(input("請輸入獎金金額:"))
overtime = int(input("請輸入加班費金額:"))
total = salary + bonus + overtime
print("薪資金額:", salary)
print("獎金金額:", bonus)
print("加班費金額:", overtime) 
print("本月實領金額為:", total) #print("本月薪資總額:" + str(total))