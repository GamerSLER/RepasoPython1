"""
Crearemos un programa en Python que gestione una pequeña biblioteca con las siguientes características:
    - Base de datos inicial
        - Crea un diccionario llamada biblioteca
        - Cada clave será el título de un libro (string) que será introducida por consola
        - Cada valor será un diccionario con la información:
            - autor -> string
            - disponible -> bool (True si está libre y False si está prestado)
        - Se solicitarán por consola todos los datos. Mínimo 3 libros.
        - Comprobaremos por consola si existe un libro. Si el libro no existe, muestra "El libro no existe en la biblio"
        - Si el libro existe, comprobaremos si está disponible (True o False).
        - Mostramos todos los libros y sus valores.
"""
biblioteca = {}

cont = True

for i in range(3):
    cont = True
    titulo = input(f"Introduce título {i+1}: ").lower()
    autorName = input("Introduce nombre del autor: ").lower()
    disponible = input("¿Está disponible? (True or False) -> ").lower()

    biblioteca[titulo] = {}

    biblioteca[titulo]["autor"] = autorName
    biblioteca[titulo]["disponibilidad"] = True if disponible == "true" else False

while cont:
    libroBuscar = input("Introduce titulo a buscar (escribe 'salir' para terminar): ").lower()
    if libroBuscar not in biblioteca.keys():
        print(f"El libro {libroBuscar} no está en la biblioteca")
    elif libroBuscar == "salir":
        cont = False
    else:
        print(biblioteca)

        # subClave = input(f"Introduce subclave (escribe 'salir' para terminar): ").lower()
        # if subClave == "salir":
        #     cont = False
        # else:
        #     subValor = input("Introduce subvalor: ")
        #     biblioteca[titulo][subClave] = subValor

print(biblioteca)