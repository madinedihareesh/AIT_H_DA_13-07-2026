'''
prime number from 1 to 100
printing stars insted of vowels
print a squre of 5 * 5 '*'
right angle triangle
reverse of a right angle triangle
pyamid
fibbonic
'''

# i=1
# while i<101:
#     j=1
#     count=0
#     while j<=i:
#         if i%j==0:
#             count+=1
#         j+=1
#     if count==2:
#         print(i,end=',')
#     i+=1     

# string=input('Enter any string: ')
# vowels='aeiouAEIOU'

# i=0
# while i<len(string):
#     if string[i] in vowels:
#         print('*',end='')
#     else:
#         print(string[i],end='')
#     i+=1        


# i=1
# while i<6:
#     j=1
#     while j<6:
#         if j<=i:
#             print('*',end=' ')
#         j+=1
#     print()    
#     i+=1    

# i=1
# while i<6:
#     print('* '*i)
#     i+=1

# i=1
# while i<6:
#     j=1
#     while j<6:
#         if j>=i:
#             print('*',end=' ')
#         j+=1
#     print()    
#     i+=1    

# i=5
# while i>0:
#     print('* '*i)
#     i-=1


i=1
while i<6:
    print(' '*(5-i)+'* '*i)
    i+=1

'''
1
2 3
4 5 6
7 8 9 10
11 12 13 14 15

1
1 2
1 2 3
1 2 3 4
1 2 3 4 5

A
B C
D E F
G H I J
K L M N O
'''
# a=0
# b=1
# i=1
# while i<11:
#     print(a)
#     c=a+b
#     a=b
#     b=c
#     i+=1
    
year=int(input('ENter the Year: '))


if year%100==0:
    if year%400==0:
        print(year,'is a leap year')
    else:
        print(year,'is not a leap year')
elif year%4==0:
    print(year,'is a leap year')
else:
    print(year,'is not a leap year')                