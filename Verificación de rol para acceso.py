# Nombre:Verificación de rol para acceso

# Entradas:
# Captura el rol ingresado por el usuario.

# Salidas:
# Indica si el acceso es concedido o denegado.

# Proceso:
# Compara el rol ingresado con el valor "Adminchiriguaro".
# Si coincide, se concede el acceso; de lo contrario, se deniega.

rol1 = str(input("Ingrese su rol (Admin/Usuario): "))
if rol1 == "AdmiFlaco":
    print("Acceso concedido")
else:
    print("Acceso denegado")