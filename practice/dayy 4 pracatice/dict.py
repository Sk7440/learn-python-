# write script to merge 2 dict

d={10:100,20:200,30:300}
d1={40:400,50:500,60:600}


for i in d1:
    d[i]=d1[i]
print(d)


# write python program to sum a dict

d1={10:100,20:200,30:300}
sum=0

for i in d1:
    sum=sum+d1[i]

print(sum)


# count the frequency of each elen=ment in list


a=[10,20,30,40,50,10,20,30,40,50,10,20,30,40,50]

d={}

for i in a:
    if i in d.keys():
        d[i]+=1
    else:
            d[i]=1
print(d)
# write code to combine 2 dict

        
d={10:100,20:200,40:300}
d1={40:400,50:500,60:600}

for i in    d1:
    if i in d.keys():
        d[i]+=d1[i]
    else:
        d[i]=d1[i]
        
print(d)