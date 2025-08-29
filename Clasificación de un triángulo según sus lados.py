# Nombre:Clasificación de un triángulo según sus lados

# Entradas:
# Captura las longitudes de los tres lados del triángulo.

# Salidas:
# Indica si el triángulo es equilátero, isósceles o escaleno.

# Proceso:
# Compara los lados entre sí:
# - Si los tres lados son iguales, es equilátero.
# - Si dos lados son iguales, es isósceles.
# - Si todos los lados son diferentes, es escaleno.


numero1=float(input("ingrese el lado 1: "))
numero2=float(input("ingrese el lado 2: "))
numero3=float(input("ingrese el lado 3: "))
if numero1 == numero2 and numero2 == numero3:
    print("El triangulo es equilatero")
elif numero1 == numero2 or numero2 == numero3 or numero1 == numero3:
    print("El triangulo es isocéles")
else: 
    print("El triangulo es escaleno")# Nombre:Clasificación de un triángulo según sus lados

# Entradas:
# Captura las longitudes de los tres lados del triángulo.

# Salidas:
# Indica si el triángulo es equilátero, isósceles o escaleno.

# Proceso:
# Compara los lados entre sí:
# - Si los tres lados son iguales, es equilátero.
# - Si dos lados son iguales, es isósceles.
# - Si todos los lados son diferentes, es escaleno.


numero1=float(input("ingrese el lado 1: "))
numero2=float(input("ingrese el lado 2: "))
numero3=float(input("ingrese el lado 3: "))
if numero1 == numero2 and numero2 == numero3:
    print("El triangulo es equilatero")
elif numero1 == numero2 or numero2 == numero3 or numero1 == numero3:
    print("El triangulo es isocéles")
else: 
    print("El triangulo es escaleno")