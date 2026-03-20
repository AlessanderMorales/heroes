import copy
import random
from dataclasses import dataclass
from statistics import mean

from deap import base, creator, tools

from config import ELITE, GEN_MAX, GEN_MIN, LIMITE_ESTANCAMIENTO, MAX_GENERACIONES, NUM_GENES, PROB_CRUCE, TAM_POBLACION
from fitness_model import funcion_fitness_personalizada
from operators import cruzar, mutar, seleccionar


@dataclass(frozen=True)
class ConfiguracionGA:
    seleccion: str
    cruce: str
    mutacion_indpb: float


@dataclass
class ResultadoCorrida:
    config: ConfiguracionGA
    semilla: int
    mejor_fitness: float
    peor_fitness: float
    fitness_promedio_final: float
    generacion_mejor: int
    diversidad_final: float
    historial_max: list[float]
    historial_promedio: list[float]
    historial_diversidad: list[float]
    mejor_individuo: list[int]


def asegurar_clases_deap():
    if not hasattr(creator, "FitnessMax"):
        creator.create("FitnessMax", base.Fitness, weights=(1.0,))
    if not hasattr(creator, "Individual"):
        creator.create("Individual", list, fitness=creator.FitnessMax)


def crear_toolbox():
    toolbox = base.Toolbox()
    toolbox.register("attr_int", random.randint, GEN_MIN, GEN_MAX)
    toolbox.register("individual", tools.initRepeat, creator.Individual, toolbox.attr_int, n=NUM_GENES)
    toolbox.register("population", tools.initRepeat, list, toolbox.individual)
    toolbox.register("evaluate", funcion_fitness_personalizada)
    toolbox.register("clone", copy.deepcopy)
    return toolbox


def evaluar_invalidos(toolbox, poblacion):
    invalidos = [ind for ind in poblacion if not ind.fitness.valid]
    for ind, fit in zip(invalidos, map(toolbox.evaluate, invalidos)):
        ind.fitness.values = fit


def calcular_diversidad(poblacion):
    if not poblacion:
        return 0.0
    diversidad_genomas = len({tuple(ind) for ind in poblacion}) / len(poblacion)
    diversidad_genes = []
    for i in range(NUM_GENES):
        valores = {ind[i] for ind in poblacion}
        diversidad_genes.append(len(valores) / (GEN_MAX - GEN_MIN + 1))
    return (diversidad_genomas + mean(diversidad_genes)) / 2


def estadisticas_poblacion(poblacion):
    fitnesses = [ind.fitness.values[0] for ind in poblacion]
    return {
        "max": max(fitnesses),
        "min": min(fitnesses),
        "promedio": mean(fitnesses),
        "diversidad": calcular_diversidad(poblacion),
    }


def ejecutar_configuracion(config, semilla):
    random.seed(semilla)
    toolbox = crear_toolbox()
    poblacion = toolbox.population(n=TAM_POBLACION)
    evaluar_invalidos(toolbox, poblacion)

    historial_max = []
    historial_promedio = []
    historial_diversidad = []
    mejor_global = tools.selBest(poblacion, k=1)[0]
    mejor_fitness = mejor_global.fitness.values[0]
    generacion_mejor = 0
    sin_mejora = 0

    est0 = estadisticas_poblacion(poblacion)
    historial_max.append(est0["max"])
    historial_promedio.append(est0["promedio"])
    historial_diversidad.append(est0["diversidad"])

    for generacion in range(1, MAX_GENERACIONES + 1):
        elites = [toolbox.clone(ind) for ind in tools.selBest(poblacion, k=ELITE)]
        padres = [toolbox.clone(ind) for ind in seleccionar(poblacion, config.seleccion, TAM_POBLACION - ELITE)]
        random.shuffle(padres)

        descendencia = []
        for i in range(0, len(padres), 2):
            a = padres[i]
            b = padres[i + 1] if i + 1 < len(padres) else toolbox.clone(padres[0])

            if random.random() < PROB_CRUCE:
                cruzar(a, b, config.cruce)

            mutar(a, config.mutacion_indpb, GEN_MIN, GEN_MAX)
            mutar(b, config.mutacion_indpb, GEN_MIN, GEN_MAX)
            del a.fitness.values
            del b.fitness.values
            descendencia.extend((a, b))

        poblacion = elites + descendencia[: TAM_POBLACION - ELITE]
        evaluar_invalidos(toolbox, poblacion)

        mejor_gen = tools.selBest(poblacion, k=1)[0]
        fit_gen = mejor_gen.fitness.values[0]
        if fit_gen > mejor_fitness:
            mejor_global = toolbox.clone(mejor_gen)
            mejor_fitness = fit_gen
            generacion_mejor = generacion
            sin_mejora = 0
        else:
            sin_mejora += 1

        est = estadisticas_poblacion(poblacion)
        historial_max.append(est["max"])
        historial_promedio.append(est["promedio"])
        historial_diversidad.append(est["diversidad"])

        if sin_mejora >= LIMITE_ESTANCAMIENTO:
            break

    est_final = estadisticas_poblacion(poblacion)
    return ResultadoCorrida(
        config=config,
        semilla=semilla,
        mejor_fitness=mejor_fitness,
        peor_fitness=est_final["min"],
        fitness_promedio_final=est_final["promedio"],
        generacion_mejor=generacion_mejor,
        diversidad_final=est_final["diversidad"],
        historial_max=historial_max,
        historial_promedio=historial_promedio,
        historial_diversidad=historial_diversidad,
        mejor_individuo=list(mejor_global),
    )


def generar_configuraciones():
    configs = []
    for seleccion_metodo in ("torneo", "ruleta", "mejores", "aleatoria"):
        for cruce_metodo in ("un_punto", "dos_puntos", "uniforme"):
            for mutacion_indpb in (0.02, 0.10, 0.30):
                configs.append(ConfiguracionGA(seleccion_metodo, cruce_metodo, mutacion_indpb))
    return configs


def resumen_configuracion(config, corridas):
    return {
        "config": config,
        "mejor": max(c.mejor_fitness for c in corridas),
        "peor": min(c.mejor_fitness for c in corridas),
        "promedio": mean(c.mejor_fitness for c in corridas),
        "gen_mejor_prom": mean(c.generacion_mejor for c in corridas),
        "div_prom": mean(c.diversidad_final for c in corridas),
        "mejor_corrida": max(corridas, key=lambda c: c.mejor_fitness),
    }
