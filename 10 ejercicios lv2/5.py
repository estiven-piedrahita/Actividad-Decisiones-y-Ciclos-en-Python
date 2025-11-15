usuario = "jefe"
contraseña = "Jefe123"
contador = 0

while contador <3:
    print( "\n=== bienvenido ===")
    ingresa_us = input(" \n ingresa el usuario : ")
    ingresa_contra = input("\n ingresa la contraseña :")
    if not ingresa_us or not ingresa_contra or ingresa_us.isspace() or ingresa_contra.isspace():
        print( "\n  error, no dejes el campo vacio, vuelve a intentarlo.")
        continue
    if ingresa_us == "jefe" and ingresa_contra == "Jefe123":
        print("\n haz ingresado correctamente..")
        break
    elif ingresa_us == "jefe" and ingresa_contra != "Jefe123":
        print("\n contraseña incorrecta, vuelve a intentarlo\n")
        contador+=1
        continue
        
    elif ingresa_us != "jefe" and ingresa_contra == "Jefe123":
        print("\n usuario incorrecto vuelve a intentarlo")
        contador+=1
        continue
    else:
        print("\ndatos incorrectos vuelve a intentarlo ")
        contador+=1 