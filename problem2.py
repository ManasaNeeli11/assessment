def pal(n):
   
   

    v=" "
    c=0
    for i in range(len(n)):
        if n[i]==" ":
            continue
        else:
            v=v+n[i]
  
    f=1
    for i in range(len(v)):
        for j in range(len(v)-1):
            # if v[i].lower() == v[j].lower() or  v[i].upper() == v[j].upper():
            #     f=0
                # break
            if v[i].islower() and v[j].isupper() or v[i].isupper() and v[j].islower():
                print(v[i])
                print(v[j])
              
    if f==0:
        return True
    else:
        return False

           
    
        
n="rac ecar"
print(pal(n))










