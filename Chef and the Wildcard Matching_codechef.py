t = int(input())

for _ in range(t):
    x = input().strip()
    y = input().strip()
    match=True
    for i in range(len(x)):
        if x[i]!=y[i] and x[i]!="?" and y[i]!="?":
            match=False
    if match:
        print("Yes")
    else:
        print("No")
