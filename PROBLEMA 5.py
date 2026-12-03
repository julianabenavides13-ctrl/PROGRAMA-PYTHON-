def calcular_total_horas(horas_dias):
    """Calcula la suma total de horas trabajadas de lunes a viernes."""
    total = 0.0
    for horas in horas_dias:
        total += horas
    return total


def clasificar_jornada(total_horas):
    """Clasifica la jornada laboral según el umbral de 40 horas semanales."""
    if total_horas > 40:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def mostrar_reporte(matriz_equipo):
    """Recorre la matriz de recursos, calcula totales y muestra el reporte."""
    print("\n--- REPORTE SEMANAL DE HORAS LABORALES ---")
    for recurso in matriz_equipo:
        nombre = recurso[0]
        horas_dias = recurso[1:6]  # Lunes, Martes, Miércoles, Jueves, Viernes

        total_horas = calcular_total_horas(horas_dias)
        clasificacion = clasificar_jornada(total_horas)

        print(
            f"Recurso: {nombre} | "
            f"Total horas: {total_horas:.1f} | "
            f"Jornada: {clasificacion}"
        )


def main():
    # Matriz con 4 recursos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_equipo = [
        ["Ana Gómez", 8, 8, 8, 8, 8],       # 40.0 -> Horario estándar
        ["Carlos Ruiz", 9, 8.5, 9, 8, 8],    # 42.5 -> Sobretiempo
        ["Laura Pérez", 7, 8, 7.5, 8, 7],    # 37.5 -> Horario estándar
        ["Diego Torres", 8, 9, 8, 8.5, 8],   # 41.5 -> Sobretiempo
    ]

    mostrar_reporte(matriz_equipo)


if __name__ == "__main__":
    main()