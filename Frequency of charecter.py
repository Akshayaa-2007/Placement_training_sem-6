# Online Python compiler (interpreter)
# Write and run Python online using this editor.
s="program"
d={}
for l in s:
    if l not in d:
        d[l]=0
    d[l]+=1
print(d)
