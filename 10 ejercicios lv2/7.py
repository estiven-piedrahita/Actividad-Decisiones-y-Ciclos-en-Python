#7 clasificacion de cliente

valor_total_compra = input("ingresa el valor total de tu compra :")
for caracter in valor_total_compra:
    if not caracter.isdigit():
        print("solo digitos")

tipo_mebresia = (" ingresa tu membresia (premium, frecuente, regular) : ")

if valor_total_compra < 0:
    print(" el monto ingresado tiene que ser mayor a 0 : ")
else:
    membresia = input(" Ingresa el tipo de membresía (activa/temporal/ninguna): ").lower()

    if valor_total_compra >= 100000 and membresia == "activa":
        print("Cliente Premium")
    elif 50000 <= valor_total_compra < 100000 or membresia == "temporal":
        print("eres un cliente frecuente ")
    else:
        print("eres un cliente Regular ")