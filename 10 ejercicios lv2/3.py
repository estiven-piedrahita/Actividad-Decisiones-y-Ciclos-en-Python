# 3 control de acceso.
while True:
    
        
    lista_restringida = [ "cesar","carlos","isabel","duvan",]
    usuario = input( " ingrese su usuario : ")
    print(f" hola {usuario} bienvenido")
    

    if usuario  in lista_restringida:
        print(" no puedes continuar, estas en la lista restringida. ")
        break 

    codigo = (input ( "\n ingrese el codigo :  "))

    if not codigo.isdigit():
        print(" solo datos numericos  ")
        continue
            
    codigo = int(codigo)

        
    if codigo % 2 == 0 or str(codigo)[-1] == "7":
        print(" ingreso permitido ")
        break
    else:
        print(" codigo invalido, vuelve a intentarlo") 