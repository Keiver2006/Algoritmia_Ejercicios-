# Nombre: Determinar si el Alumno aprobo o reprobo el examen
# ------------------------------------------------------------
# - numero (int): Numero ingresado por el usuario 
#
# Salida: 
# - Mensaje indicado si el estudiante aprobo o reprobo
#
# Proceso: 
# - Si el numeo > 3.0 aprobo:
# - En caso contrario reprobo:
#

(" verificar si el alumno aprobo o reprobo el examen" )
numero = float(input("ingresar numero"))
if numero >= 3.0:
 print("El estudiante aprobo")
else: 
  print("el estudiante reprobó") 