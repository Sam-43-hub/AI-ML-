list = [23, 53 , 54, 23, 54, 76, 6, 7, 24, 13, 24, 98, 80, 96, 60]
newList = []
i = 0
for i in list:
    if i not in newList:
        newList.append(i)

print("list without duplication: ", newList)