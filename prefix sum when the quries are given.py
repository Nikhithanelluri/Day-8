l=list(map(int,input().split(',')))
n=int(input())
p=[]
s=0
i=0
while i<len(l):
    s+=l[i]
    p.append(s)
    i+=1
r=[]
i=0
while i<n:
    a,b=map(int,input().split(','))
    if a==0:
        ans=p[b]
    else:
        ans=p[b]-p[a-1]
    r.append(ans)
    i+=1
print(r)
