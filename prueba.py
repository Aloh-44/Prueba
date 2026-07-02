estudiantes = []

def mostrar_menu():
    print("========MENÚ PRINCIPAL=======")
    print("1. Agregar estudiante")
    print("2. Buscar estudiante")
    print("3. Eliminar estudiante")
    print("4. Actualizar estados")
    print("5. Mostrar estudiantes")
    print("6. Salir")
    print("=============================")


def leer_opcion():
    try:

        opcion = int(input("Ingrese una opción (1-6): "))
        return opcion
    except ValueError:
        return 0


def validar_nombre(nombre):
    return nombre.strip != ""

def validar_edad(edad):
    try:
        edad = int(edad)
        return edad > 0 
    except ValueError:
        return False

def validar_nota(nota):
    try:
        nota = float(nota)
        return 1.0 <= nota >= 7.0
    except ValueError:
        return False

def agregar_estudiante():
    nombre = input("Ingrese nombre del estudiante: ")
    edad = int(input("Ingrese la edad del estudiante: "))
    nota = float(input("Ingrese la nota del estudiante: "))

    if not validar_nombre(nombre):
        print("ERROR: El nombre no puede estar vacío ni tener espacios")
        return
    elif not validar_edad(edad):
        print("ERROR: La edad debe ser un número entero mayor que cero")
        return
    elif not validar_nota(nota):
        print("ERROR: La nota debe ser un número decimal entre 1.0 y 7.0")
        return
    
    


        

        



    