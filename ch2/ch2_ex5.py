#計算BMI=體重/身高^2
height = float(input("請輸入身高(cm):"))
weight = float(input("請輸入體重(kg):"))
height = height / 100
bmi = weight / (height ** 2)
print("身高 %d 公分," "體重 %d 公斤," "BMI值為 %.2f" % (height * 100, weight, bmi))