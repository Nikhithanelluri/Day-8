l=list(map(int,input().split(',')))
k=int(input())
i=0
j=0
s=0
c=0
while(j<len(l)):
    s=s+l[j]
    while (s>k):
        s=s-l[i]
        i+=1
    if s<=k:
        j+=1
        if s==k:
            c+=1
print(c)
        
        
