#Karlo Ramsés Del Razo Tovar

# Ejemplo de uso de 5 librerías básicas de Python (sin instalación previa)

import math
import random
import datetime
import os
import sys

# 1. math: Calcular raíz cuadrada y usar pi
numero = 16
raiz = math.sqrt(numero)
print(f"La raíz cuadrada de {numero} es {raiz}")
print(f"El valor de pi es {math.pi}")

# 2. random: Generar un número aleatorio
numero_aleatorio = random.randint(1, 10)
print(f"Número aleatorio entre 1 y 10: {numero_aleatorio}")

# 3. datetime: Obtener la fecha y hora actual
fecha_actual = datetime.datetime.now()
print(f"Fecha y hora actual: {fecha_actual}")

# 4. os: Obtener el directorio actual
directorio_actual = os.getcwd()
print(f"Directorio actual: {directorio_actual}")

# 5. sys: Obtener la versión de Python
version_python = sys.version
print(f"Versión de Python: {version_python}")
