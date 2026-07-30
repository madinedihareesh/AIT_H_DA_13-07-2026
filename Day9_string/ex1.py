'''
c-style formatting
.format
formatted string
'''
product='Hard disk'
size=500
price=199.23

print(product,'of',size,'GB is costing about dollers',price)

'''
%s string
%i integer
%f,%f,%g
'''

print('%s of %i GB is costing about %g dollers'%(product,size,price))

print('{1} of {2} GB is costing about {0} dollers'.format(price,product,size))

print(f'{product} of {size} is costing about {price} dollers')