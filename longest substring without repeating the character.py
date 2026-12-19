s=input()
t=[]
i=0
j=0
mx=0
while(j<len(s)):
    while s[j] in t:
        t.remove(s[i])
        i+=1
    t.append(s[j])
    mx=max(mx,j-i+1)
    j+=1
print(mx)
