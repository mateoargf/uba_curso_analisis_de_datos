a = True
b = False

print(a and a) # True
print(a and b) # False

print(a or b) # T or F --> True
print(b or b) # F or F --> False

print((3<4) and (4<5)) # T and T --> True
print((3<4) and (6<5)) # T and F --> False

# negación --> not
resultado = a and a # T and T --> True

print(f'resultado de not (a and a) es {not resultado}')

resultado = a and b # T and F --> False

print(f'resultado de not (a and b) es {not resultado}')