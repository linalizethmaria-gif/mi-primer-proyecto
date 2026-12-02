# Función que cuenta cuántos títulos cumplen con la calificación y el año mínimo
def contar_titulos_destacados(catalogo, calificacion_minima, anio_limite):
    contador = 0
    
    # Recorremos cada fila (título) dentro de la matriz
    for titulo in catalogo:
        anio = titulo[1]          # Columna 1: Año de lanzamiento
        calificacion = titulo[2]  # Columna 2: Calificación (1 a 10)
        
        # Lógica de negocio: cumplir ambos criterios simultáneamente
        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1
            
    return contador

# --- Programa principal ---
# 1. Matriz con 7 títulos: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
videoteca = [
    ["Dune: Parte Dos", 2024, 8.8, "Ciencia Ficción"],
    ["Oppenheimer", 2023, 8.5, "Drama"],
    ["Inception", 2010, 8.8, "Ciencia Ficción"],
    ["Spider-Man: Across the Spider-Verse", 2023, 8.7, "Animación"],
    ["The Batman", 2022, 7.8, "Acción"],
    ["Interstellar", 2014, 8.7, "Ciencia Ficción"],
    ["Intensamente 2", 2024, 7.6, "Animación"]
]

# 2. Criterios establecidos
umbral_calificacion = 8.0
anio_minimo = 2022

# 3. Llamado a la función
total_encontrados = contar_titulos_destacados(videoteca, umbral_calificacion, anio_minimo)

# 4. Salida de resultados
print("=== REPORTE DE VIDEOTECA DIGITAL ===")
print(f"Criterios: Calificación >= {umbral_calificacion} y Año >= {anio_minimo}")
print(f"Total de títulos que cumplen con ambos criterios: {total_encontrados}")
