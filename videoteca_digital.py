# ---------------------------------------------------------------
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Problema 4: Videoteca digital
# Estudiante: Angella
# Grupo: 213022_1164
# ---------------------------------------------------------------
# Descripción:
# Programa que recorre la matriz del catálogo de una videoteca y cuenta
# cuántos títulos tienen una calificación mayor o igual a un umbral
# y, al mismo tiempo, un año de lanzamiento mayor o igual a un año límite.
# ---------------------------------------------------------------

# Matriz del catálogo (datos de ejemplo)
# Formato de cada fila: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
catalogo = [
    ["Inception", 2010, 8.8, "Ciencia ficción"],
    ["Titanic", 1997, 7.9, "Romance"],
    ["Coco", 2017, 8.4, "Animación"],
    ["Parasite", 2019, 8.5, "Suspenso"],
    ["Avatar", 2009, 7.9, "Ciencia ficción"],
    ["Encanto", 2021, 7.2, "Animación"],
    ["Oppenheimer", 2023, 8.3, "Drama"],
    ["El Rey León", 1994, 8.5, "Animación"],
]


# ---------------------------------------------------------------
# Función 1: muestra el catálogo completo en forma de tabla
# ---------------------------------------------------------------
def mostrar_catalogo(matriz):
    print("CATÁLOGO DE LA VIDEOTECA")
    print("-" * 60)
    print(f"{'Título':<20}{'Año':<8}{'Calificación':<15}{'Género'}")
    print("-" * 60)
    for fila in matriz:
        print(f"{fila[0]:<20}{fila[1]:<8}{fila[2]:<15}{fila[3]}")
    print("-" * 60)


# ---------------------------------------------------------------
# Función 2: cuenta los títulos que cumplen los dos criterios
# Recibe la matriz, el umbral de calificación y el año límite.
# Devuelve la cantidad de títulos que cumplen AMBOS criterios.
# ---------------------------------------------------------------
def contar_titulos(matriz, umbral_calificacion, anio_limite):
    contador = 0
    for fila in matriz:
        anio = fila[1]
        calificacion = fila[2]
        if calificacion >= umbral_calificacion and anio >= anio_limite:
            contador = contador + 1
    return contador


# ---------------------------------------------------------------
# Función 3: pide un número al usuario y lo valida
# Repite la pregunta hasta que el número esté entre el mínimo y el máximo
# ---------------------------------------------------------------
def pedir_numero(mensaje, minimo, maximo):
    while True:
        try:
            valor = float(input(mensaje))
            if minimo <= valor <= maximo:
                return valor
            else:
                print(f"Error: escribe un número entre {minimo} y {maximo}.")
        except ValueError:
            print("Error: debes escribir un número válido.")


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------
print("===== VIDEOTECA DIGITAL =====")
mostrar_catalogo(catalogo)

opcion = "s"
while opcion == "s":
    # Se definen los criterios de búsqueda
    umbral = pedir_numero("Escribe la calificación mínima (1 a 10): ", 1, 10)
    anio_limite = int(pedir_numero("Escribe el año límite de lanzamiento (1900 a 2026): ", 1900, 2026))

    # Se llama a la función que cuenta los títulos
    total = contar_titulos(catalogo, umbral, anio_limite)

    # Salida
    print()
    print(f"Criterios: calificación >= {umbral} y año >= {anio_limite}")
    print(f"Total de títulos que cumplen ambos criterios: {total}")
    print()

    opcion = input("¿Deseas hacer otra consulta? (s/n): ").lower()

print("Gracias por usar la videoteca digital.")
