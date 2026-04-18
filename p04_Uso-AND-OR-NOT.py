#Karlo Ramsés Del Razo Tovar
edad = int(input("Ingresa tu edad: "))
tiene_credencial = input("¿Tienes credencial de estudiante? (s/n): ")

# Uso de AND
if edad >= 18 and tiene_credencial == "s":
    print("Eres mayor de edad y tienes credencial")

# Uso de OR
if edad < 18 or tiene_credencial == "s":
    print("Eres menor de edad o tienes credencial")

# Uso de NOT
if not (edad >= 18):
    print("No eres mayor de edad")