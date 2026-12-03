
def mostrar_menu():
    """Muestra las opciones del menú (no recibe ni retorna nada)."""
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar atleta")
    print("2. Buscar atleta")
    print("3. Eliminar atleta")
    print("4. Actualizar estado")
    print("5. Mostrar atletas")
    print("6. Salir")
    print("====================================")


def leer_opcion():
    """Lee la opción del usuario y la retorna solo cuando es válida (1 a 6)."""
    while True:
        try:
            opcion = int(input("Seleccione una opción: "))
            if 1 <= opcion <= 6:
                return opcion
            print("Error: la opción debe estar entre 1 y 6.")
        except ValueError:
            print("Error: debe ingresar un número entero.")




def validar_nombre(nombre):
    """El nombre no puede estar vacío ni tener solo espacios."""
    return nombre.strip() != ""


def validar_edad(edad_texto):
    """La edad debe ser un número entero mayor que cero."""
    try:
        edad = int(edad_texto)
        return edad > 0
    except ValueError:
        return False


def validar_rendimiento(rendimiento_texto):
    """El rendimiento debe ser un número decimal entre 0.0 y 10.0 (incluidos)."""
    try:
        rendimiento = float(rendimiento_texto)
        return 0.0 <= rendimiento <= 10.0
    except ValueError:
        return False


# ---------------- OPCIONES ----------------

def agregar_atleta(lista_atletas):
    """Opción 1: solicita los datos, los valida y agrega el atleta a la lista."""
    nombre = input("Ingrese el nombre del atleta: ")
    edad_texto = input("Ingrese la edad del atleta: ")
    rendimiento_texto = input("Ingrese el rendimiento del atleta (0.0 - 10.0): ")

    datos_validos = True

    if not validar_nombre(nombre):
        print("Error: el nombre no puede estar vacío ni contener solo espacios.")
        datos_validos = False

    if not validar_edad(edad_texto):
        print("Error: la edad debe ser un número entero mayor que cero.")
        datos_validos = False

    if not validar_rendimiento(rendimiento_texto):
        print("Error: el rendimiento debe ser un número entre 0.0 y 10.0.")
        datos_validos = False

    if datos_validos:
        atleta = {
            "nombre": nombre.strip(),
            "edad": int(edad_texto),
            "rendimiento": float(rendimiento_texto),
            "activo": False  
        }
        lista_atletas.append(atleta)
        print(f"Atleta '{atleta['nombre']}' registrado correctamente.")
    else:
        print("El atleta no fue registrado.")


def buscar_atleta(lista_atletas, nombre):
    """Opción 2: retorna la posición del atleta con ese nombre, o -1 si no existe."""
    for i in range(len(lista_atletas)):
        if lista_atletas[i]["nombre"] == nombre:
            return i
    return -1


def mostrar_datos_atleta(atleta):
    """Muestra los datos de un atleta con el formato solicitado."""
    if atleta["activo"]:
        estado = "ACTIVO"
    else:
        estado = "INACTIVO"
    print(f"Nombre: {atleta['nombre']}")
    print(f"Edad: {atleta['edad']}")
    print(f"Rendimiento: {atleta['rendimiento']}")
    print(f"Estado: {estado}")


def eliminar_atleta(lista_atletas, nombre):
    """Opción 3: elimina el atleta usando la función de búsqueda."""
    posicion = buscar_atleta(lista_atletas, nombre)
    if posicion != -1:
        lista_atletas.pop(posicion)
        print(f"El atleta '{nombre}' fue eliminado correctamente.")
    else:
        print(f"El atleta '{nombre}' no se encuentra registrado.")


def actualizar_estado(lista_atletas):
    """Opción 4: activo = True si rendimiento >= 7.5, si no False (a todos)."""
    for atleta in lista_atletas:
        if atleta["rendimiento"] >= 7.5:
            atleta["activo"] = True
        else:
            atleta["activo"] = False


def mostrar_atletas(lista_atletas):
    """Opción 5: actualiza el estado de todos y luego los muestra."""
    actualizar_estado(lista_atletas)
    print("\n=== LISTA DE ATLETAS ===")
    if len(lista_atletas) == 0:
        print("No hay atletas registrados.")
        return
    for atleta in lista_atletas:
        print()
        mostrar_datos_atleta(atleta)
        print("*" * 42)




def main():
    atletas = []
    opcion = 0

    while opcion != 6:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            agregar_atleta(atletas)

        elif opcion == 2:
            nombre = input("Ingrese el nombre del atleta a buscar: ")
            posicion = buscar_atleta(atletas, nombre)
            if posicion != -1:
                print(f"\nAtleta encontrado en la posición {posicion}:")
                mostrar_datos_atleta(atletas[posicion])
            else:
                print(f"El atleta '{nombre}' no se encuentra registrado.")

        elif opcion == 3:
            nombre = input("Ingrese el nombre del atleta a eliminar: ")
            eliminar_atleta(atletas, nombre)

        elif opcion == 4:
            actualizar_estado(atletas)
            print("Estado de los atletas actualizado correctamente.")

        elif opcion == 5:
            mostrar_atletas(atletas)

        elif opcion == 6:
            print("Gracias por usar el sistema. Vuelva Pronto")


main()
