# Nombre: Verificar si un usuario es mayor de edad
# -------------------------------------------------------------------
# Entradas:
#   - numero (int): Edad ingresada por el usuario
#
# Salidas:
#   - Mensaje indicando si el usuario es mayor o menor de edad
#
# Proceso:
#   - Si numero >= 18 => es mayor de edad
#   - En caso contrario => es menor de edad

("verificar si un usuario es mayor de edad")

numero = int(input("ingresar numero"))

if numero > 18:
  print("usted es mayor de edad")
else:
  print("usted es menor de edad")