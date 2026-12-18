num=int(input())
for i in range(num):
    add_num=int(input())
    out=0
    digits=[int(d) for d in str(add_num)]
    for n in digits:
        out+=n
    print(out)
