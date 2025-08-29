# Nombre: deternimar calcular descunto segun comprar
#-------------------------------------------------------
#Entradas: 
#  - numero (int): numero ingresado por el usuario
#
#Salidas:
#  - Mensaje indicado por el descuento segun la comprar
#
#Proceso:
#  - Si el numero > 10000:
#  - Descuento = comprar * 0.15


("calcular descuento según comprar") 
numero = int(input("ingresar numero"))
if numero > 10000:
 print("descuento = comprar * 0.15")
else:
  print ("descuento = 0")