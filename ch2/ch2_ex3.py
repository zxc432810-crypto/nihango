#圓面積半*半*3.14
#圓周長半*2*3.14
r = int(input("請輸入圓半徑:"))
area = r ** 2 * 3.14
circumference = 2 * r * 3.14
print("圓形長為: %.2f" % r, "面積為: %.2f" % area, "周邊長為: %.2f" % circumference)