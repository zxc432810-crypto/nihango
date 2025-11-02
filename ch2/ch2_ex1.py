#一年一班有2位同學，設計程式讓老師分別輸入2位同學的成績，並計算出2位同學的平均成績。

name1 = str(input("請輸入第一位同學的姓名:"))
score1 = int(input("請輸入第一位同學的成績:"))
name2 = str(input("請輸入第二位同學的姓名:"))
score2 = int(input("請輸入第二位同學的成績:"))
print("姓名   成績")
print("%3s  %3d" % (name1, score1))
print("%3s  %3d" % (name2, score2))
total = score1 + score2
print("成績總分為:", total)