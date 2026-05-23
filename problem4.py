arr=[1,2,3,4,5]
v=[]
t=5
m=[]
for i in range(len(arr)):
    for j in range(i+1,len(arr)):
        if arr[i]+arr[j]==t:
            m.append(arr[i])
            m.append(arr[j])
            v.append(m)
            m=[]
        else:
            print("m[]")
print(v)