scores = []
names =[]
for i in range(1,4):
    name = input("請輸入第%s同學的名字:" % (i))
    inscore = int(input("請輸入第%s同學的成績:" % (i)))
    names.append(name)
    scores.append(inscore)
scores2=sorted(scores,reverse=True) # 由大到小排序
n = scores .index(scores2[0])
print("姓名: %s  成績: %d" % (names[n], scores[n]))