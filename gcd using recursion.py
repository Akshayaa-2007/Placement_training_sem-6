def gcdn(a,b):
    if b==0:
        return a
    return gcdn(b,a%b)
print(gcdn(24,16))
