# a=10
# s='hello world'
# print(a.__sizeof__())
# print(s.__sizeof__())


# s='abc'
# print(id(s))
# s='abcd'
# print(id(s))

# res=s.capitalize()
# print(res,s)

# s='AchieversIT'

# s1=s.find('ieve')
# print(s1)

s='achieversit'

# print(s.find('i',s.find('i')+1))

# print(s.rfind('b'))

# print(s.index('e'))
# print(s.rindex('e'))
# print(s.index('b'))


# print(len(s))
# print(len(s.ljust(15,'$')))
# print(s.ljust(15,'$'))
# print(s.rjust(15,'$'))

# print(s.zfill(15))

# print(len('  Hello   '))
# print(len('  Hello   '.strip()))

# print(s.center(15,'$'))

# print(s.count('i'))


# print(s.replace('i','h'))

# s1='/'
# s2='abc'
# print(s1.join(s2))

print('peter parker jason'.split(' ',1))
print('peter parker jason'.rsplit(' ',1))

print('''Hi there!
      hello world
      how are you
      are you ding fine
      i am doing grate
'''.splitlines())


print(s.startswith('a'))

print(s.removeprefix('ach'))
print(s.removesuffix('it'))


print('employee@aqchieversit.com'.partition('@'))


print('HELLO'.lower())
print('world'.upper())
print('back to the feature'.title())
print('python'.capitalize())
print('HeLlO wOrLd'.swapcase())


print('acsdvbskd'.isalpha())
print('123'.isnumeric())
print('abc123'.isalnum())


print(isinstance(22,float))