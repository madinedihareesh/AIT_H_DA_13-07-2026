l=[1,2,3,4,5,6,7,8,9]
l1=[[1,2,3],[4,5,6],[7,8,9]]
l2=[[9,8,7],[6,5,4],[3,2,1]]

# print(l1[0][0])

'''
1 2 3  9 8 7
4 5 6  6 5 4
7 8 9  3 2 1
'''

# for i in l1:
#     for j in i:
#         print(j,end=' ')
#     print()    
l3=[]
i=0
while i<len(l1):
    j=0
    a=[]
    while j<len(l1[i]):
        x=l1[i][j]+l2[i][j]
        a.append(x)
        j+=1
    print( )
    l3.append(a) 
    i+=1  

print(l3)     