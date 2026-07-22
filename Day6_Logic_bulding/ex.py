'''
1234
print the digits in a number
sum of the digits in a number
how to travers through string
palendrome of a number
palendrome of a string
finding the factors of a number
print wether the number is a prime number or not
'''
# number=int(input('Enter any number: '))

# # while number>0:
# #     res=number%10 ##4,##3,##2,1
# #     print(res)
# #     number//=10 ##number=123,number=12,number=1,0
# sum=0
# while number>0:
#     res=number%10
    
#     sum+=res
#     number//=10
# print(sum)  

# string='AchieversIT'

# i=0
# while i<len(string):
#     print(string[i])
#     i+=1

# number=122
# dup=number
# reverse=0
# while number>0:
#     res=number%10
#     reverse=reverse*10+res
#     number//=10
# if dup==reverse:
#     print(dup,' is a palndrome')
# else:
#     print(dup,'is not a palandrome')     

# string='AchieversIT'
# i=len(string)-1
# rev=''

# while i>=0:
#     chr=string[i]
#     rev+=chr
#     i-=1
# if string==rev:
#     print(string,'is a palndrome')
# else:
#     print(string,'is not a palendrome')      

number=13
i=1
count=0
while i<=number:
    if number%i==0:
        print(i)
        count+=1
    i+=1
print('the factors of a number',number,'is :',count)
if count==2:
    print(number,'is a prime number')
else:
    print(number,'is not a prime number')            