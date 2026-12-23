# cook your dish here
test=int(input())
for i in range(test):
    size=int(input())
    price=input().split()
    dic={}
    valid=True
    for p in price:
        if p not in dic:
            dic[p]=0
        dic[p]+=1
        if dic[p]>2:
            valid=False
            break
    if valid:
        print("Yes")
    else:
        print("No")
