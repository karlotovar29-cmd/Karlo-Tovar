#Karlo Ramsés Del Razo Tovar
compra = float(input("Ingresa el monto de tu compra: "))

if compra > 500:
    descuento = compra * 0.10  # 10% de descuento
    total = compra - descuento
    print("Tienes un descuento de:", descuento, "pesos")
    print("El total a pagar es:", total, "pesos")
else:
    print("No aplica descuento. El total a pagar es:", compra, "pesos")