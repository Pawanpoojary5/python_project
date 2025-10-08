t1=(1,2,3,4,5,6)
t2=(7,8,9)
t3=(print(t1[0:3]))
for i in range(len(t1)):
    if(t1[i]%2)==0:
        print(f"Even{t1[i]}")
print(t1+t2)