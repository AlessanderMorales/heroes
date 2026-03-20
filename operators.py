from deap import tools


def seleccionar(poblacion, metodo, cantidad):
    if metodo == "torneo":
        return tools.selTournament(poblacion, k=cantidad, tournsize=3)
    if metodo == "ruleta":
        return tools.selRoulette(poblacion, k=cantidad)
    if metodo == "mejores":
        return tools.selBest(poblacion, k=cantidad)
    if metodo == "aleatoria":
        return tools.selRandom(poblacion, k=cantidad)
    raise ValueError(f"Metodo de seleccion no soportado: {metodo}")


def cruzar(individuo_a, individuo_b, metodo):
    if metodo == "un_punto":
        tools.cxOnePoint(individuo_a, individuo_b)
        return
    if metodo == "dos_puntos":
        tools.cxTwoPoint(individuo_a, individuo_b)
        return
    if metodo == "uniforme":
        tools.cxUniform(individuo_a, individuo_b, indpb=0.5)
        return
    raise ValueError(f"Metodo de cruce no soportado: {metodo}")


def mutar(individuo, indpb, gen_min, gen_max):
    tools.mutUniformInt(individuo, low=gen_min, up=gen_max, indpb=indpb)
