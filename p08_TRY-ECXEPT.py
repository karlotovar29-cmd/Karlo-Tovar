#Karlo Ramsés Del Razo Tovar
import math

# Creamos una lista vacía para almacenar las calificaciones
calificaciones = []

try:
    # Pedimos 3 calificaciones al usuario
    for i in range(3):
        nota = float(input(f"Ingrese la calificación {i+1}: "))
        calificaciones.append(nota)

    # Calculamos el promedio
    promedio = sum(calificaciones) / len(calificaciones)

    # Redondeamos el promedio usando math
    promedio_redondeado = math.floor(promedio)  # redondea hacia abajo
    # También podrías usar math.ceil(promedio) para redondear hacia arriba

    print(f"Calificaciones: {calificaciones}")
    print(f"Promedio: {promedio}")
    print(f"Promedio redondeado: {promedio_redondeado}")

except ValueError:
    print("Error: Debes ingresar solo números válidos.")
except Exception as e:
    print(f"Ocurrió un error inesperado: {e}")