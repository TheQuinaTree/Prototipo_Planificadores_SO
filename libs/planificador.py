def _fcfs(lista):
    gantt, fin, t = [], {}, 0
    for i in sorted(range(len(lista)), key=lambda i: lista[i]["llegada"]):
        p = lista[i]
        t = max(t, p["llegada"])
        gantt.append((p["nombre"], t, t + p["rafaga"]))
        t += p["rafaga"]
        fin[i] = t
    return gantt, fin


def _sjf(lista):
    gantt, fin, t = [], {}, 0
    pendientes = list(range(len(lista)))
    while pendientes:
        listos = [i for i in pendientes if lista[i]["llegada"] <= t]
        if not listos:
            t = min(lista[i]["llegada"] for i in pendientes)
            continue
        i = min(listos, key=lambda i: (lista[i]["rafaga"], lista[i]["llegada"]))
        pendientes.remove(i)
        gantt.append((lista[i]["nombre"], t, t + lista[i]["rafaga"]))
        t += lista[i]["rafaga"]
        fin[i] = t
    return gantt, fin


def _round_robin(lista, quantum):
    gantt, fin, t = [], {}, 0
    restante = [p["rafaga"] for p in lista]
    pendientes = sorted(range(len(lista)), key=lambda i: lista[i]["llegada"])
    cola = []

    def encolar(hasta):
        while pendientes and lista[pendientes[0]]["llegada"] <= hasta:
            cola.append(pendientes.pop(0))

    encolar(t)
    while cola or pendientes:
        if not cola:
            t = lista[pendientes[0]]["llegada"]
            encolar(t)
        i = cola.pop(0)
        uso = min(quantum, restante[i])
        gantt.append((lista[i]["nombre"], t, t + uso))
        t += uso
        restante[i] -= uso
        encolar(t)
        if restante[i]:
            cola.append(i)
        else:
            fin[i] = t
    return gantt, fin


def planificador(lista, algoritmo="FCFS", quantum=10):
    """Planifica `lista` y devuelve (gantt, tiempo_espera_promedio).

    algoritmo: "FCFS", "SJF" o "RR". gantt es una lista de (nombre, inicio, fin).
    """
    algoritmos = {
        "FCFS": _fcfs,
        "SJF": _sjf,
        "RR": lambda l: _round_robin(l, quantum),
    }
    clave = str(algoritmo).upper()
    if clave not in algoritmos:
        raise ValueError(f"Algoritmo no soportado: {algoritmo!r} (use FCFS, SJF o RR)")
    if clave == "RR" and quantum <= 0:
        raise ValueError("quantum debe ser mayor que cero")
    if not lista:
        return [], 0.0

    gantt, fin = algoritmos[clave](lista)
    esperas = [fin[i] - p["llegada"] - p["rafaga"] for i, p in enumerate(lista)]
    return gantt, sum(esperas) / len(esperas)
