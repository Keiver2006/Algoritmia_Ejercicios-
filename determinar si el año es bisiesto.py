# Nombre: determinar si el año es bisiesto
# -------------------------------------------
# Entrada:
# - numero (int): numero ingresado por el usuario
#
# Salidas:
# - Mensaje indicando si el año es bisiesto o no 
#
# Proseco: 
# - verifica si año ccumple las condiciones para ser bisiesto:
# - Divide entre 4 y no entre 100, o divible entre 400 

("verificar si un año es bisiesto")
año = int(input("ingresar anio"))
if  (año % 4 == 0 and año % 100 != 0) or (año % 400 == 0):
 print("el año es bisiesto")
else:
  print("el año no es bisiesto")