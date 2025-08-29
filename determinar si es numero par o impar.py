#nombre: determinar si es numero par o impar 
#--------------------------------------------------
#Entradas:
#  - numero ingresado por el usuario
#
#salidas: 
#  - mensaje indicado si el numero es par o impar 
#  - si el numero > 2 == 0: es par 
#  - En caso contrario => no es par 

numero = int(input("ingresar numero"))

if numero  % 2 == 0:
 print ("el numero es par")
else:
  print ("el numero es impar")