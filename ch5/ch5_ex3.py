scores = []
total = 0
for i in range(1,6):
    inscore = int(input("請輸入第%s同學的成績:" % (i)))
    scores.append(inscore)
for score in scores:
    total += score
avg = total / (len(scores))
print("本班總成績:%d分,平均成績:%5.2f分" % (total, avg))
