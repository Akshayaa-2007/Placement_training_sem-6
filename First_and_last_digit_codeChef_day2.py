# cook your dish here
num=int(input())
for _ in range(num):
    s=input().strip()
    ans=int(s[0])+int(s[-1])
    print(ans)
