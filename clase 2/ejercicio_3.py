 
# Ejercicio 3
# Escribir un programa que pida al usuario un número entero y muestre por pantalla si es par o impar.

nro = int(input("Escriba un número entero: "))

if nro % 2 == 0:
   print(f"{nro} es par")
else:
   print(f"{nro} es impar")