import random
from deap import base, creator, tools


def configurar_ga():
    if not hasattr(creator, "FitnessMax"):
        creator.create("FitnessMax", base.Fitness, weights=(1.0,))
    if not hasattr(creator, "Individual"):
        creator.create("Individual", list, fitness=creator.FitnessMax)

    toolbox = base.Toolbox()
    toolbox.register("attr_int", random.randint, 0, 10)
    toolbox.register("individual", tools.initRepeat, creator.Individual, toolbox.attr_int, n=8)
    toolbox.register("population", tools.initRepeat, list, toolbox.individual)
    toolbox.register("select", tools.selRoulette)
    
    return toolbox

# ==========================================
# 2. FUNCIÓN DE FITNESS: FILOSOFÍA MUTANTE
# ==========================================
def evaluar_mutante(individuo):
    """
    Calcula el fitness basado en Poder Especial y Control Ético.
    Aplica penalización si el poder es incontrolable.
    """
    poder = individuo[6]
    etica = individuo[7]
    
    # Fórmula: Poder(x6) + Ética(x4)
    fitness_base = (poder * 6) + (etica * 4)
    
    # Penalización de Inestabilidad (Poder > 8 y Ética < 7)
    penalizacion = 0
    if poder > 8 and etica < 7:
        penalizacion = 50
    
    resultado = fitness_base - penalizacion
    
    # La Ruleta requiere valores positivos (PDF de Teoría 6.1)
    return (max(1, resultado),)

# ==========================================
# 3. FUNCIONES AUXILIARES DE VISUALIZACIÓN
# ==========================================
def imprimir_heroe(heroe, indice):
    f = heroe.fitness.values[0]
    # Resaltamos los genes clave para el Mutante (Poder y Ética)
    print(f"🧬 Mutante {indice:02d} | Genes: {heroe} | ⚡ Poder: {heroe[6]} | ⚖️ Ética: {heroe[7]} | 👉 Fitness: {f}")

def mostrar_titulo(texto):
    print("\n" + "="*60)
    print(f" {texto} ".center(60, " "))
    print("="*60)

# ==========================================
# 4. EJECUCIÓN PRINCIPAL
# ==========================================
def main():
    # Inicializar herramientas
    toolbox = configurar_ga()
    
    # Crear población inicial de 10 individuos
    poblacion = toolbox.population(n=100)
    
    mostrar_titulo("🧪 X-GENOME LABS: POBLACIÓN INICIAL ALEATORIA")
    
    # Evaluar a la población
    for i, ind in enumerate(poblacion):
        ind.fitness.values = evaluar_mutante(ind)
        imprimir_heroe(ind, i)

    # Seleccionar 5 sobrevivientes por Ruleta
    sobrevivientes = toolbox.select(poblacion, k=5)

    mostrar_titulo("🎰 SELECCIÓN POR RULETA (PROXIMA GENERACIÓN)")
    print(f"Se han seleccionado {len(sobrevivientes)} mutantes con mayor probabilidad de éxito.\n")
    
    for i, ind in enumerate(sobrevivientes):
        imprimir_heroe(ind, i)

if __name__ == "__main__":
    main()