# cook your dish here
n=int(input())
for i in range(n):
    s=int(input())
    rev_num=0
    while s>0:
        digit=s%10
        rev_num=rev_num*10+digit
        s//=10
    print(rev_num)
    
