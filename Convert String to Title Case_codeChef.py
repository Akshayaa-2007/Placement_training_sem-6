# cook your dish here
n=int(input())
for i in range(n):
    s=input().split()
    sen=[]
    for word in s:
        if word.isupper():
            sen.append(word)
        else:
            sen.append(word.title())
        
            
    print(" ".join(sen)) 
