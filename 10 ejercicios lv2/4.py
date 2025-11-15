# 4 resgistro de asistentes
lista = []
i = 0
while True:
    nombres = input( " ingresa un nombre o escribe (FIN) para salir :  ").lower()
    if not nombres or nombres.isspace():
        print("No dejes espacios vacios. ")
        continue
    elif nombres == "fin":
        break
    else:
        lista.append(nombres)
        i += 1
if len(nombres) != len(set(nombres)):
    print( "hay nombres repetidos ")
else:
    print( "no hay nombres repetidos")
print(f" el total de nombres ingresados es : {i}")