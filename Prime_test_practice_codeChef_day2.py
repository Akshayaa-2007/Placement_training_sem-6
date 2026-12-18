# cook your dish here
num=int(input())
for _ in range(num):
    s=int(input())
    if (s<=1):
        print("no")
        continue
    is_prime=True
    for j in range(2,int(s**0.5)+1):
        if (s%j==0):
            is_prime=False
            break
    if is_prime:
        print("yes")
    else:
        print("no")
