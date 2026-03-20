from statistics import mean

import matplotlib.pyplot as plt

from config import BASE_DIR, FILOSOFIA, SEMILLAS, STARTUP
from fitness_model import justificacion_fase_1


def describir_config(config):
    nivel_mut = "muy baja" if config.mutacion_indpb <= 0.03 else "media" if config.mutacion_indpb <= 0.12 else "alta"
    return (
        f"seleccion={config.seleccion:9s} | "
        f"cruce={config.cruce:10s} | "
        f"mutacion={config.mutacion_indpb:.2f} ({nivel_mut})"
    )


def observacion_rapida(resumen):
    if resumen["div_prom"] < 0.25:
        return "Convergencia muy agresiva; riesgo de estancamiento prematuro."
    if resumen["div_prom"] > 0.85 and resumen["promedio"] < 350:
        return "Mucha diversidad, pero costo en explotacion (fitness menor)."
    if resumen["gen_mejor_prom"] <= 12:
        return "Converge rapido y mantiene rendimiento competitivo."
    return "Balance razonable entre exploracion y explotacion."


def guardar_grafico(mejor_corrida):
    salida = BASE_DIR / "curva_mejor_configuracion.png"
    x = list(range(len(mejor_corrida.historial_max)))

    plt.figure(figsize=(10, 5))
    plt.plot(x, mejor_corrida.historial_max, label="Fitness maximo", linewidth=2)
    plt.plot(x, mejor_corrida.historial_promedio, label="Fitness promedio", linewidth=2)
    plt.plot(x, mejor_corrida.historial_diversidad, label="Diversidad", linewidth=2)
    plt.xlabel("Generacion")
    plt.ylabel("Valor")
    plt.title("Evolucion - mejor configuracion")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(salida)
    plt.close()
    return salida


def generar_reporte(registros, mejor_registro, ruta_grafico):
    ruta = BASE_DIR / "reporte_experimentos.txt"
    lineas = [
        "INTRODUCCION: EL RETO",
        "Startup de bioingenieria que compite por crear un superheroe con algoritmo genetico.",
        "",
        "FASE 1 - DISENO DEL CONTRATO",
        f"Startup: {STARTUP}",
        f"Filosofia: {FILOSOFIA}",
        "Funcion fitness (resumen): combinacion lineal + interacciones no lineales con penalizacion por riesgo.",
        f"Justificacion: {justificacion_fase_1()}",
        "",
        "FASE 2 - CONSTRUCCION Y EXPERIMENTACION",
        f"Semillas por configuracion: {', '.join(str(s) for s in SEMILLAS)}",
        "",
        "REGISTRO DE CONFIGURACIONES",
        "Formato: mejor | peor | promedio (sobre 5 ejecuciones)",
    ]

    for i, r in enumerate(registros, start=1):
        lineas.append(f"{i:02d}. {describir_config(r['config'])}")
        lineas.append(
            "    "
            f"mejor={r['mejor']:.2f} | peor={r['peor']:.2f} | promedio={r['promedio']:.2f} | "
            f"gen_mejor_prom={r['gen_mejor_prom']:.2f} | div_prom={r['div_prom']:.3f}"
        )
        lineas.append(f"    observacion: {observacion_rapida(r)}")

    lineas.extend(
        [
            "",
            "RESPUESTAS GUIA (RESUMEN)",
            f"Mejor fitness: {describir_config(mejor_registro['config'])}",
            "Convergencia rapida: revisar menor gen_mejor_prom en el registro.",
            "Convergencia prematura: suele aparecer cuando la diversidad promedio cae mucho.",
            "Hipotesis de bloques constructivos: cruces de 1 y 2 puntos preservan bloques utiles; uniforme explora mas.",
            "Rol de mutacion: baja explota, alta explora; nivel medio suele equilibrar ambos efectos.",
            "",
            f"Mejor individuo observado: {mejor_registro['mejor_corrida'].mejor_individuo}",
            f"Grafico: {ruta_grafico}",
        ]
    )

    ruta.write_text("\n".join(lineas), encoding="utf-8")
    return ruta


def imprimir_resumen(mejor, ruta_reporte, ruta_grafico):
    print("\n=== MEJOR CONFIGURACION ===")
    print(describir_config(mejor["config"]))
    print(
        f"mejor={mejor['mejor']:.2f} | peor={mejor['peor']:.2f} | promedio={mejor['promedio']:.2f} "
        f"| gen_mejor_prom={mejor['gen_mejor_prom']:.2f} | div_prom={mejor['div_prom']:.3f}"
    )
    print(f"Mejor individuo: {mejor['mejor_corrida'].mejor_individuo}")
    print(f"Reporte: {ruta_reporte}")
    print(f"Grafico: {ruta_grafico}")
