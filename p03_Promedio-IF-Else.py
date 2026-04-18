#Karlo Ramsés Del Razo Tovar

# Programa para calcular el promedio de tres notas y determinar si aprueba o no

# Pedir las tres notas al usuario
nota1 = float(input("Ingresa la primera nota: "))
nota2 = float(input("Ingresa la segunda nota: "))
nota3 = float(input("Ingresa la tercera nota: "))

# Calcular el promedio
promedio = (nota1 + nota2 + nota3) / 3

# Usar IF y Else para determinar el resultado
if promedio >= 6.0:
    print(f"Tu promedio es {promedio:.2f}. ¡Aprobaste!")
else:
    print(f"Tu promedio es {promedio:.2f}. Reprobaste.")
