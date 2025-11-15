#8 encuesta de preferencia
positivas = 0
negativas = 0

while True:
    print(" cuando quieras salir ingresa 0 ")
    edad = input("Ingresa tu edad: ")
    if edad.isdigit():
        edad = int(edad)
    
        break
    else:
        print("Edad inválida, intenta otra vez.")

while edad > 0:
    pregunta = input("¿Te gusta programar? (si/no): ").strip().lower()

    while pregunta not in ["si", "no"]:
        print("Respuesta inválida.")
        pregunta = input("¿Te gusta programar? (si/no): ").strip().lower()

    if pregunta == "si":
        positivas += 1
    else:
        negativas += 1
