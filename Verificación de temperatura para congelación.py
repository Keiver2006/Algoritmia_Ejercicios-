#Nombre: Verificación de temperatura para congelación

# Entradas:
# Captura la temperatura solo en uso numerico:

# Salidas:
# Indica si la temperatura es suficiente para congelar o no.

# Proceso:
# Compara la temperatura con 1 grado. Si es menor que 1, se consider

numero1 = float(input("Ingrese la temperatura: "))
if numero1>= 1:
    print("La temperatura no es suficiente para congelar.")
else:
    print("La temperatura es suficiente para congelar.")