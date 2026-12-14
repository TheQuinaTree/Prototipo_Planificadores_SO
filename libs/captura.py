import math
import time

import psutil


def capturar_procesos_reales(limite=10, intervalo=1.0, capturas=10):
    """Observa los procesos durante `intervalo` segundos, dividido en `capturas` lecturas.

    rafaga:  CPU total consumida en la ventana (ms).
    llegada: ms (desde el inicio de la ventana) en que se vio actividad por primera vez.
    """
    if isinstance(limite, bool) or not isinstance(limite, int):
        raise TypeError("limite debe ser un entero")
    if limite <= 0:
        raise ValueError("limite debe ser mayor que cero")
    if isinstance(intervalo, bool) or not isinstance(intervalo, (int, float)):
        raise TypeError("intervalo debe ser un número")
    if not math.isfinite(intervalo) or intervalo <= 0:
        raise ValueError("intervalo debe ser un número finito mayor que cero")
    if isinstance(capturas, bool) or not isinstance(capturas, int):
        raise TypeError("capturas debe ser un entero")
    if capturas <= 0:
        raise ValueError("capturas debe ser mayor que cero")

    datos = {}
    for proc in psutil.process_iter(["name", "nice"]):
        try:
            t = proc.cpu_times()
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue
        cpu = t.user + t.system
        datos[proc.pid] = {
            "proc": proc,
            "nombre": proc.info["name"] or "?",
            "prioridad": proc.info["nice"],
            "cpu_inicio": cpu,
            "cpu_ultimo": cpu,
            "llegada": None,
        }

    paso = intervalo / capturas
    for k in range(capturas):
        time.sleep(paso)
        for d in datos.values():
            try:
                t = d["proc"].cpu_times()
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
            cpu = t.user + t.system
            if cpu > d["cpu_ultimo"] and d["llegada"] is None:
                d["llegada"] = round(k * paso * 1000)
            d["cpu_ultimo"] = cpu

    lista = []
    for pid, d in datos.items():
        rafaga = round((d["cpu_ultimo"] - d["cpu_inicio"]) * 1000)
        if rafaga > 0 and "Idle" not in d["nombre"]:
            lista.append({
                "pid": pid,
                "nombre": d["nombre"],
                "prioridad": d["prioridad"],
                "rafaga": rafaga,
                "llegada": d["llegada"] or 0,
            })

    lista.sort(key=lambda p: p["rafaga"], reverse=True)
    return lista[:limite]
