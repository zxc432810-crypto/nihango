subjects = ["Chinese", "Math", "English"]
scores = [85, 79, 93]
for i in range(len(scores)): #等同於for i in range(3):
    print("%s成績:%d分" %(subjects[i], scores[i]))