# cook your dish here
n=int(input())
for i in range(n):
    s=int(input())
    result=1
    for num in range(1,s+1):
        result*=num
    print(result)
    
