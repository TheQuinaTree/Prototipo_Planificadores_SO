ANCHO_BARRA = 50


def visualizar_cola_listos(lista):
    print("\n--- Cola de listos ---")
    for p in lista:
        print(
            f"PID: {p['pid']:<6} | Proceso: {p['nombre']:<20} | "
            f"Prioridad: {str(p['prioridad']):<4} | Ráfaga: {p['rafaga']} ms | "
            f"Llegada: {p['llegada']} ms"
        )


def visualizar_gantt(gantt):
    print("\n--- Diagrama de Gantt ---")
    if not gantt:
        print("(sin datos)")
        return

    total = max(fin for _, _, fin in gantt)
    escala = ANCHO_BARRA / total
    for nombre, inicio, fin in gantt:
        barra = " " * int(inicio * escala) + "█" * max(1, int((fin - inicio) * escala))
        print(f"{nombre[:18]:<18} {inicio:>5}-{fin:<5} ms |{barra}")
    print(f"{'':<18} {'':<12} 0{total:>{ANCHO_BARRA}} ms")
