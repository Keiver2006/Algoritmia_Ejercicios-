# Nombre: Determinar si un número es positivo
# -------------------------------------------------------------------
# Entradas:
#   - numero (int): Número ingresado por el usuario
#
# Salidas:
#   - Mensaje indicando si el número es positivo o no
#
# Proceso:
#   - Si numero > 0 entonces es positivo
#   - En caso contrario, no es positivo

numero = int(input("ingrese un numero"))

if numero > 0:
 print("el numero es positivo")
else: 
  print("el numero no es positivo")