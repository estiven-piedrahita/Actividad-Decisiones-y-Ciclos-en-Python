
while True:

    print( "\n BUEN DIA, POR FAVOR INGRESA LA SIGUIENTE INFORMACION ...")
    edad = int(input("\n ingresa tu edad : "))
    if edad <= 0 :
           print ("\n ingresa correctamente la edad, tienes que ser un digito mayor a 0.  ")
           continue
    elif edad <18: 
            print( "\n no puedes participar la edad minima es 18 años. ")
            break
    
    while True:
        licencia = input("\n tienes licencia de conduccion vigente (si/no) : ").lower()
        if licencia != "si" and licencia != " no":
            print("\n ¡¡error!!. Tienes que ingresar si/no")
            continue
        else: 
             break

    while True:
        vehiculo = input( "¿\n posee vehiculo propio  o un vehiculo prestado autorizado ? ( si/no ) :  ").lower()
        if vehiculo != "si" and vehiculo != "no":
            print(" ¡¡error!!. tienes que ingresar si/no ")
            continue
        else: 
             break

    if edad >= 18 and licencia == "si" and vehiculo == "si":
            print ( "\n eres apto para participar en la competencia ")
            break
    else : 
            print( "\n no eres apto para participar en la carrera ")
            break 
