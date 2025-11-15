#6 analisis numerico

n1 = int(input("ingresa tu primer numero : "))
n2 = int(input("ingresa tu segundo numero :  "))
n3 = int(input(" ingresa el tercer numero : "))

if n1 > 0 and n2 > 0 and n3 > 0:
    print("Los tres números son positivos.")
elif n1 < 0 or n2 < 0 or n3 < 0:
    print("Al menos uno de los números es negativo.")
elif (n1 == 0 and n2 != 0 and n3 != 0) or \
     (n2 == 0 and n1 != 0 and n3 != 0) or \
     (n3 == 0 and n1 != 0 and n2 != 0):
    print("Exactamente uno de los números es cero.")