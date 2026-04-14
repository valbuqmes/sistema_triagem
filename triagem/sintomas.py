from validacao.validacoes import ler_intervalo

def ler_sintomas():
    sintomas = {}

    sintomas["vias_aereas"] = ler_intervalo("Vias aéreas (1-5): ", 1, 5)
    sintomas["traumas"] = ler_intervalo("Traumas (1-5): ", 1, 5)
    sintomas["respiracao"] = ler_intervalo("Respiração (1-5): ", 1, 5)
    sintomas["circulacao"] = ler_intervalo("Circulação (1-5): ", 1, 5)
    sintomas["neurologico"] = ler_intervalo("Neurológico (1-5): ", 1, 5)

    return sintomas