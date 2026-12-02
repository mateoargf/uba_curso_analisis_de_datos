# Operador AND --> True (todas las condiciones evaluadas deben ser true)

# TABLA DE VERDAD
# (3<4) and (4<5) --> True y True --> True
# (3<4) and (5<4) --> True y False --> False

# Operador OR (con que haya al menos un True) --> True
# (3<4) or (5<4) --> True y False --> True

# Negación --> Va negar el resultado
# True --> False
# False --> True
# (3<4) --> True, not (3<4) --> False
# (5<4) --> False, not (5<4) --> True

# Variables booleanas
print(4<5) # True
print(4>5) # False

# realizar comparaciones de datos
print(6==6) # el '==' se utiliza para realizar comparaciones, '=' asignaciones --> True

print(6==4) # False

x = True
y = False
z = 4>5

print(type(x))
print(type(y))
print(type(z))

print(x)
print(y)
print(z)
