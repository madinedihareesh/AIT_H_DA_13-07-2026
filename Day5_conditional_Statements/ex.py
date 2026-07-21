'''
Simple if
if else
if elif else 
nested condtional statements
match case 
terianry oparator
'''
'''age=int(input('Enter the value for age: '))
if age>=18:
    print('Elisble for VOTE')'''

# print('Hello world')
# print('A' < 'a')
# print('\u0041')

'''going_out=True
if going_out:
    print('I have to ware footware')'''


# number=10
# if number%2==0:
#     print('even')
# else:
#     print('odd')   


# marks=int(input('Enter the student marks percentage: '))
# if marks>0 and marks<=100:
#     if marks>=90 and marks<=100:
#         print('Grade A')
#     elif marks>=70 and marks<90:
#         print('Grade B') 
#     elif marks>=50 and marks<70:
#         print('Grade C')
#     else:
#         print('Grade F')
# else:
#     print('ENter valid marks')                   


day=int(input('Enter a number: '))

match day:
    case 1:
        print('Mon')
    case 2:
        print('Tus')
    case 3:
        print('Wed')
    case 4:
        print('Thru')
    case 5:
        print('Fri')
    case 6:
        print('Sat')
    case 7:
        print('Sun')
    case _:
        print('Enter a number between 1 - 7')   


result='even' if 11%2==0 else 'odd' 
print(result)       
