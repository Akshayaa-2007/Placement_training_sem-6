# COOK YOUR DISH HERE
n=int(input())
for i in range(n):
    sp=input().split()
    num_1=int(sp[0])
    num_2=int(sp[-1])
    print(num_1%num_2)
