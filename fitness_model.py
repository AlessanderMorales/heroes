def justificacion_fase_1():
    return (
        "Nuestra funcion prioriza Poder Especial y Control Etico porque queremos heroes muy fuertes "
        "sin que se vuelvan peligrosos. Usamos una combinacion lineal de todos los atributos para "
        "valorar utilidad general, y agregamos interacciones no lineales: sinergia poder-control y "
        "penalizaciones por sobrecarga o desbalance. Asi evitamos el perfil trivial de todos los genes "
        "en 10 y favorecemos un heroe potente, controlado y util en situaciones reales."
    )


def funcion_fitness_personalizada(individuo):
    fuerza, velocidad, inteligencia, resistencia, agilidad, carisma, poder, etica = individuo

    fitness = (
        fuerza * 2
        + velocidad * 2
        + inteligencia * 4
        + resistencia * 3
        + agilidad * 2
        + carisma * 1
        + poder * 6
        + etica * 5
    )

    fitness += 0.8 * (poder * etica)

    if poder >= 8 and etica >= 7:
        fitness += 20
    if inteligencia >= 7 and resistencia >= 7:
        fitness += 12

    if poder > 8 and etica < 7:
        fitness -= 55

    extremos = sum(1 for x in individuo if x >= 9)
    if extremos > 3:
        fitness -= ((extremos - 3) ** 2) * 8

    fitness -= 2 * abs(fuerza - velocidad)
    fitness -= 2 * abs(resistencia - agilidad)

    return (max(1, round(fitness, 2)),)


def seguridad_gobierno(individuo):
    inteligencia = individuo[2]
    poder = individuo[6]
    etica = individuo[7]
    penalizacion = poder if poder > 8 else 0
    return (etica * 2) + (inteligencia * 1.5) - penalizacion
