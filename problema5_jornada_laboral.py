"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 5: Horas trabajadas por un equipo durante la semana

Descripción:
    A partir de una matriz con las horas trabajadas de lunes a viernes por
    cada recurso, el programa calcula el total de horas semanales y clasifica
    la jornada laboral como "Sobretiempo" o "Horario estándar".
"""

# ---------------------------------------------------------------------------
# CONSTANTES
# ---------------------------------------------------------------------------
UMBRAL_HORAS = 40  # Límite semanal de horas (se excede si el total es > 40)
CLASIF_SOBRETIEMPO = "Sobretiempo"
CLASIF_ESTANDAR = "Horario estándar"

# ---------------------------------------------------------------------------
# DATOS INICIALES (matriz con 4 recursos)
# Formato por fila: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
# ---------------------------------------------------------------------------
horas_equipo = [
    ["Carlos Pérez",   8, 8, 9, 8, 8],    # 41 horas -> Sobretiempo
    ["Laura Gómez",    8, 8, 8, 8, 8],    # 40 horas -> Horario estándar (caso límite)
    ["Andrés Torres",  9, 10, 9, 8, 7],   # 43 horas -> Sobretiempo
    ["Marta Ruiz",     6, 7, 8, 6, 5],    # 32 horas -> Horario estándar
]


# ---------------------------------------------------------------------------
# MÓDULO (FUNCIÓN)
# ---------------------------------------------------------------------------
def evaluar_jornada(registro):
    """
    Calcula el total de horas semanales de un recurso y clasifica su jornada.

    Parámetros:
        registro (list): [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]

    Retorna:
        tuple: (total_horas, clasificacion)
    """
    total_horas = 0

    # Estructura repetitiva: se recorren únicamente las horas diarias
    # (se omite la posición 0, que contiene el nombre del recurso).
    for indice in range(1, len(registro)):
        total_horas += registro[indice]

    # Estructura condicional: clasificación de la jornada
    if total_horas > UMBRAL_HORAS:
        clasificacion = CLASIF_SOBRETIEMPO
    else:
        clasificacion = CLASIF_ESTANDAR

    return total_horas, clasificacion


# ---------------------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------------------
def main():
    print("=" * 62)
    print("      INFORME DE JORNADA LABORAL SEMANAL")
    print("=" * 62)
    print(f"{'Recurso':<20}{'Total horas':>12}   {'Clasificación':<18}")
    print("-" * 62)

    # Estructura repetitiva: se recorre cada fila (recurso) de la matriz
    for fila in horas_equipo:
        nombre = fila[0]
        total, clasificacion = evaluar_jornada(fila)
        print(f"{nombre:<20}{total:>12}   {clasificacion:<18}")

    print("=" * 62)
    print(f"Umbral de referencia: {UMBRAL_HORAS} horas semanales "
          f"(se considera sobretiempo si se supera).")


if __name__ == "__main__":
    main()
