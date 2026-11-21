a = [1,2,3,4,5,6,7,8,9,10]
for i in a:
    p = i*i
    print(p)

#foro found a value in a list
b = [1,4,9,16,25,36,49,64,81,100]
s = 49
idx = 0
for i in b:
    if(i==s):
        print("Number is found", idx)
    idx += 1