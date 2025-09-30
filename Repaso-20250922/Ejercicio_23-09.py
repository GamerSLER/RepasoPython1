"""
Construir un programa en Python que gestione un pequeño registro de personajes y equipos de Marvel.
    - Crea un diccionario llamado marvel donde cada clave sea un nombre de un personaje y su valor sea otro
        diccionario.
    - El valor debe de tener los siguientes elementos:
        - alias -> nombre de superhéroe.
        - team -> será un array unidimensional. Valores añadidos por consola. "Avengers", "X-men", ...
        - powers -> lista de poderes (array de strings)
        - isAvailable -> Si está disponible o no (True o False)
        - rating -> valoración del personaje 0.0 al 10.0 (float)

    Incluir al menos 3 personajes. Todos los datos se introducen de forma manual.

    - Mostrar todos los personajes introducidos.
    - Mostrar todos los nombres de los personajes que estén disponibles.
    - Buscar un personaje, comprobar si existe o no. Si existe, decir los poderes de ese personaje.
    - Decir que personaje es el que tiene más rating de todos los introducidos
        (Este ejercicio es complejo, No es obligatorio).
"""
Marvel = {}
for i in range(2):
    cont = True
    nombreR = input("Introduce nombre: ").lower()
    Marvel[nombreR] = {}

    alias = input("Introduce alias: ").lower()
    Marvel[nombreR]["alias"] = alias

    cantTeams = int(input("Introduce la cantidad de equipos en las que estuvo el personaje: "))
    equipos = []
    for j in range(0, cantTeams):
        team = input(f"{j+1}. Introduce equipo(s): ").lower()
        equipos.append(team)
        Marvel[nombreR]["team(s)"] = equipos

    tienePoderes = input("¿Tu personaje tiene poderes? ('Si' o 'No'): ").lower()
    poderes = []
    if tienePoderes == "si":
        cantPoderes = int(input("Introduce la cantidad de poderes del personaje: "))
        for n in range(0, cantPoderes):
            powers = input(f"{n+1}. Introduce poder(es): ").lower()
            poderes.append(powers)
            Marvel[nombreR]["Poder(es)"] = poderes

    esDisponible = input("¿Tu personaje está disponible? ('Si' o 'No'): ").lower()
    if esDisponible == "si":
        esDisponible = True
    else:
        esDisponible = False
    Marvel[nombreR]["Disponible"] = esDisponible

    rating = float(input("Califica el personaje del 1 al 10: "))
    Marvel[nombreR]["Rating"] = rating


print("\n--- Todos los personajes ---")
for personaje, datos in Marvel.items():
    print(f"\nNombre real: {personaje}")
    for clave, valor in datos.items():
        print(f"   {clave}: {valor}")

print("\n--- Personajes Disponibles ---")
for personaje, datos in Marvel.items():
    if datos["Disponible"] is True:
        print(f"\nNombre real: {personaje}")
        for clave, valor in datos.items():
            print(f"   {clave}: {valor}")
