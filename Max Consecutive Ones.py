l=list(map(int,input().split(',')))
k=int(input())
i=0
c=0
mx=0
for j in range (len(l)):
    if l[j]==0:
        c+=1
    while c>k:
        if l[i]==0:
            c-=1
        i+=1
    mx=max(mx,j-i+1)
print(mx)
