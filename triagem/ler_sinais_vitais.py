from validacao.validacoes import ler_float
from validacao.validacoes import ler_intervalo

def ler_sinais_vitais():

    
    print("\n============= INSIRA OS DADOS VITAIS =============")

    sinais = {}

    sinais["frequencia_respiratoria"] = ler_float("Frequência respiratória: ")
    sinais["pressao_arterial"] = input("Pressão arterial (ex: 120x80): ")
    sinais["frequencia_cardiaca"] = ler_float("Frequência cardíaca: ")
    sinais["temperatura"] = ler_float("Temperatura corporal: ")
    sinais["nivel_consciencia"] = ler_intervalo("Nível de consciência (1-5): ", 1, 5)
    sinais["dor"] = ler_intervalo("Dor (0 a 10): ", 0, 10)

    return sinais