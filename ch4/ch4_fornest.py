for i in range(1, 6):
    print("外部第%d次迴圈，內部執行%d次迴圈:"  %(i ,i), end=" ")
    for j in range(1,i+1):
        print("#", end="")
    print()  # 換行