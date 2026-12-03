catalogo = [
    ["Dune: Parte Dos", 2024, 8.8, "Ciencia Ficción"],
    ["Oppenheimer", 2023, 8.5, "Drama"],
    ["Spider-Man: A través del Spider-Verso", 2023, 8.7, "Animación"],
    ["El Padrino", 1972, 9.2, "Crimen"],
    ["Matrix", 1999, 8.7, "Ciencia Ficción"],
    ["Intensamente 2", 2024, 7.6, "Animación"],
    ["Morbius", 2022, 5.2, "Acción"],
    ["Parásitos", 2019, 8.5, "Suspenso"],
    ["Interestelar", 2014, 8.7, "Ciencia Ficción"],
    ["El Caballero de la Noche", 2008, 9.0, "Acción"],
    ["John Wick 4", 2023, 7.7, "Acción"],
    ["El Viaje de Chihiro", 2001, 8.6, "Animación"],
    ["Whiplash", 2014, 8.5, "Drama"],
    ["Joker", 2019, 8.4, "Crimen"],
    ["La Isla Siniestra", 2010, 8.2, "Suspenso"]
]

def filtrar_titulos(matriz, calificacion_minima, anio_limite, genero_buscado):
    encontradas = []
    for titulo in matriz:
        anio = titulo[1]
        calificacion = titulo[2]
        genero = titulo[3]
        if calificacion >= calificacion_minima and anio >= anio_limite and genero == genero_buscado:
            encontradas.append(titulo)
    return encontradas

generos_disponibles = []
for titulo in catalogo:
    if titulo[3] not in generos_disponibles:
        generos_disponibles.append(titulo[3])

while True:
    print("\n--- Nueva búsqueda ---")
    umbral_calificacion = float(input("Ingresa la calificación mínima (1 a 10): "))
    anio_minimo = int(input("Ingresa el año límite (ej. 2020): "))

    print("\nGéneros disponibles:")
    for i, genero in enumerate(generos_disponibles, start=1):
        print(f"{i}. {genero}")

    opcion = int(input("Selecciona el número del género: "))
    genero_seleccionado = generos_disponibles[opcion - 1]

    resultados = filtrar_titulos(catalogo, umbral_calificacion, anio_minimo, genero_seleccionado)

    print(f"\nCriterios: Calificación >= {umbral_calificacion} | Año >= {anio_minimo} | Género: {genero_seleccionado}")
    print(f"Total de títulos que cumplen con los criterios: {len(resultados)}")

    if resultados:
        print("\nPelículas encontradas:")
        for pelicula in resultados:
            print(f"- {pelicula[0]} ({pelicula[1]}) | Calificación: {pelicula[2]}")
    else:
        print("\nNo se encontraron películas con esos criterios.")

    continuar = input("\n¿Deseas hacer otra búsqueda? (s/n): ").strip().lower()
    if continuar != "s":
        print("Búsqueda finalizada.")
        break