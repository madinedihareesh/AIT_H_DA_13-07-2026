# l=[10,23.54,23+9j,True,'List',10]
'''
List is mutable ordered collection of hetro elements,
which allows duplicates

'append', 'clear', 'copy', 'count', 'extend', 'index',
 'insert', 'pop', 'remove', 'reverse', 'sort'

append add the element at the end of the list
clear clearing all the elements from the list
copy() hellow copy
count() no of elements 
extend for adding a sequence at the ending of the list
index
insert at a spacific indeex
pop reving the last element
remove removing the element based on given value from the list
reverse create the reverse of a list
sort arrangging in asc or desc 
'''
# for i in l:
#     print(i)

# l1=[1,2,3]
# l2=[4,5,6] 
# l3=l1+l2  
# print(l3) 
# print(l1*3)

l=[1,2,3,4,5,6,7,8,9,10]

# sliceing oparator [0] index, [0:5],[0::1]

# l1=l[::-1]
# print(l1)

# l[15:15]=[11,12,13]
# print(l)

# del(l[2])
# print(l)

# s=range(1,11)
# l=list(s)
# print(l)

'''l.append(11)
print(l)
print(id(l))

l1=l;l2=l.copy()
l.append(12)
print(id(l))

print(id(l2))

print(l2)

# l.extend('python')
# print(l)
# l.insert(0,15)
# print(l)

l.pop()
print(l)

l.remove(11)
print(l)'''

# l=[90,20,40,70,60,10,30,80,50,100]
# l.sort(reverse=True)
# print(l)

# l.clear()
# print(l)
# del(l)
# print(l)

l=[x for x in range(1,11)]
print(l)