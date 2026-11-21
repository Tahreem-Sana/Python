i = (1, 2, 3, 4, 5)
#break statement
idx = 0
while (idx<len(i)):
    if (i[idx]==3):
        print("The number is found at index",idx)
        break
    else:
        print("The number is not found at index",idx, "Findinggggg...")
    idx+=1
    