# print positive and negative elemts of list

l=[-1.-23.23,12,56,232,6,-45]


print("poitive elments are")
for i in l:
    if i>=0:
        print(i)
print("negative elements are")
for i in l:
    if i<0:
        print(i)
        
        
        
        # mean
l=[233,234,4454,6767,324,2345,5645,6456,454,5345,3]
sum = 0
for i inl:
    sum=sum+i
    
print(sum/len(l))


t=[1232,234,656,3,34,56,678,34,3,5776,87,86,345,23423,4]

largest=l[0]
index=0
for i in range(len(l)):
    if l[i] > largest:
        largest = l[i]
        index=i

print(largest)


l=[342342,3435,4657,6,453,423,354,6457,5675,6,54,5,34,45,45,4,5]

largest=[0]
sec_largest=l[0]

for i in l:
    if >largest:
        sec_largest=largest
        largest=i
    elif i > sec_largest:
        sec_largest=i

print(sec_largest,largest)


l=[22,433,23,23,55,22,2233,1,2,3,4,5,3,2,4,2,]

for i in range (len(a)-1):
    if a[i] < a[i+1]:
        continue
    else:
        print("your list is not sorted")
        break
else:
    print("your list is not ordered")