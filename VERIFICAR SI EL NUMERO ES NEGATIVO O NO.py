# Nombre: determinar si un numero es negativo
# ---------------------------------------------
# Entrada: 
#  - numero (int): numero ingresado por el usuario
#
# Salida
# - Mensaje indicando si el numero es negativo o no
#
# Proceso:
# - Si numero > 0 => es negativo
# - en caso contrario => no es negativo
("determine si un numero es negativo")
numero = int(input("ingresar numero"))
if numero < 0: 
  print("el numero es negativo")
else: 
  print("el numero no es negativo")