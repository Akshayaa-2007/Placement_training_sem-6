# cook your dish here
n=int(input())
for i in range(n):
    num=input().strip()
    valid=False
    for j in range(len(num)-2):
        slicing=num[j:j+3]
        if slicing=='010' or slicing=='101':
            valid=True
            break
    if valid:
        print("Good")
    else:
        print("Bad")
