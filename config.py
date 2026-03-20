from pathlib import Path

ATRIBUTOS = (
    "fuerza",
    "velocidad",
    "inteligencia",
    "resistencia",
    "agilidad",
    "carisma",
    "poder_especial",
    "control_etico",
)

GEN_MIN = 0
GEN_MAX = 10
NUM_GENES = 8

TAM_POBLACION = 60
MAX_GENERACIONES = 40
LIMITE_ESTANCAMIENTO = 10
ELITE = 2
PROB_CRUCE = 0.85
SEMILLAS = (42, 7, 21, 84, 101)

BASE_DIR = Path(__file__).resolve().parent

STARTUP = "GenForge Labs"
FILOSOFIA = "Mutante controlado: gran poder especial, pero seguro y estable"
