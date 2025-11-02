scores = []
total = inscore = 0
while(inscore != -1):
    inscore = int(input("請輸入成績:"))
    if(inscore != -1):
        scores.append(inscore)
print("共有%d學生" % (len(scores)))
for score in scores:
    total += score
average = total / len(scores)
print("總成績：%d 分，平均成績：%5.2f 分" % (total, average))