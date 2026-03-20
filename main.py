from config import SEMILLAS
from ga_engine import (
    asegurar_clases_deap,
    ejecutar_configuracion,
    generar_configuraciones,
    resumen_configuracion,
)
from reporting import generar_reporte, guardar_grafico, imprimir_resumen


def main():
    asegurar_clases_deap()
    registros = []

    for config in generar_configuraciones():
        corridas = [ejecutar_configuracion(config, semilla) for semilla in SEMILLAS]
        registros.append(resumen_configuracion(config, corridas))

    registros.sort(
        key=lambda r: (r["promedio"], r["div_prom"], -r["gen_mejor_prom"]),
        reverse=True,
    )

    mejor = registros[0]
    ruta_grafico = guardar_grafico(mejor["mejor_corrida"])
    ruta_reporte = generar_reporte(registros, mejor, ruta_grafico)
    imprimir_resumen(mejor, ruta_reporte, ruta_grafico)


if __name__ == "__main__":
    main()
