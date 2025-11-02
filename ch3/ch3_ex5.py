year = int(input("請輸入一個西元年："))
if year % 100 == 0:
    if year % 400 == 0:
        print("西元 %d 年是閏年" % year)
    else:
        print("西元 %d 年不是閏年" % year)
else:
    if year % 4 == 0:
        print("西元 %d 年是閏年" % year)
    else:
        print("西元 %d 年不是閏年" % year)