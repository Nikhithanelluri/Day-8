s=input()
c=0
t=[]
d={')':'(',']':'[','}':'{'}
for i in s:
    if i in '([{':
        t.append(i)
    else:
        if len(t)!=0 and t[-1]==d[i]:
            t.pop()
        else:
            c+=1
print(c+len(t))
