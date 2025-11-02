scores=[]
while True:
    inscore=input("請輸入學生的成績:")
    if (inscore ==""):
        break
    scores.append(int(inscore))

scores2=sorted(scores)
print("成績由低至高排序:", scores2)