l=list(map(int,input().split(',')))
k=int(input())
c=0
t=l[:k]
if (len(set(t))==k):
    c+=1
t.pop(0)
for i in range(k,len(l)):
    t.append(l[i])
    if len(set(t))==k :
        c+=1
    t.pop(0)
print(c)
