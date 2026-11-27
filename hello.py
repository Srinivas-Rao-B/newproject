x=input()
def pal(x):
    return x==x[::-1]
if pal(x):
    print("yes")
else:
    flag=0
    y=[]
    for ch in x:
        y.append(ch)
    for i in range(len(y)):
        r=''
        s=y[i]
        y.remove(s)
        for j in y:
            r+=j
        if pal(r):
            print("yes, removing",y[i])
            flag=1
            break
        y.insert(i,s)
    if flag==0:
        print("Not possible")



# y=[]
# z=[]
# for i in range(len(x)-1):
#     if x[i]==x[i+1]:
#         y.append(x[i])
#     elif x[i]!=x[i+1]:
#         y.append(x[i])
#         z.append(y[0])
#         z.append(len(y))
#         y=[]
# y.append(x[-1])
# z.append(y[0])
# z.append(len(y))
# r=''
# for i in z:
#     r+=str(i)
# print(r)