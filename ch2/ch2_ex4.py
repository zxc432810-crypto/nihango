#公制轉英制公式1 inch(英吋) = 2.54cm
tall = float(input("請輸入身高(公分):"))
inch = tall / 2.54 #公分轉英吋
ft = int(inch / 12) #英吋轉呎 1呎=12吋
inch2 = inch % 12 #取餘數
print("身高 %d" % tall, "公分等於","%d" % ft, "呎","%d" % inch2, "吋")
