#packing


adress=(46,"cheesestreet","chinatown",4279487,"london")
print(adress)
print(type(adress))
print(adress[2])
for adresses in adress:
    print(adresses)

#change list to tuple
numbers=[435,3232,56,76]
print(numbers)
print(type(numbers))
change=tuple(numbers)
print(change)
print(type(change))
changer=list(change)
print(changer)
print(type(changer))
#unpacking
pop=(332,997,87)
n1,n2,n3=pop
print(n1)
print(n2)
print(n3)
#tuple with 1 
how=("apple",)
print(how)
print(type(how))
