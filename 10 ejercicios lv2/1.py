while True:
    print( "\n Hola buen dia,  por favor ....")
    edad = int(input("  ingresa tu edad : "))
    if edad <=0:
        print(" ingrese una edad mayor a 0, vuelve a intentarlo ")
        continue
    elif edad <6:
            print ( " es un menor de 6 años denominado como : --> infante ")
            continue
    
    que_hace = input(" ¿si estudias ingresa (estudio), si trabajas ingresa (trabajo) " \
    "y si no trabajas ingresa (no trabajo) ?:  ").lower()
    
    if edad <=17 and que_hace == "estudio":
        print(" \n eres un menor entre 6 y 17 años que estudia denominado como : --> estudiante escolar ")

    elif edad <=25  and que_hace == "estudio":
        print(" \n persona mayor de edad entre los 18 y 25 años denominado como : --> universitario")

    elif edad <60 and que_hace == "trabajo":
        print( " \n persona mayor de 25 años que trabaja, denominado como : --> adulto activo  ")

    elif edad >= 60 and que_hace == "no trabajo":
        print(" \n persona mayor de 60 años que no trabaja, denominado como :  --> adulto mayor jubilado")
    else:
        print( " \n denominado como --> no determinado ")