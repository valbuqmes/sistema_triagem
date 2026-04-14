from filas.fila_atendimento_prioridade import chamar_para_triagem
from triagem.ler_sinais_vitais import ler_sinais_vitais
from triagem.sintomas import ler_sintomas
from .calcular_gravidade import calcular_gravidade_sintomas
from filas.fila_atendimento import adicionar_fila_atendimento


def realizar_triagem():

    paciente = chamar_para_triagem()

    if not paciente:
        print("Nenhum paciente para triagem")
        return

    print(f"\nTRIAGEM DO PACIENTE: {paciente['nome']}")

    sinais = ler_sinais_vitais()
    paciente["sinais_v"] = sinais

    sintomas = ler_sintomas()
    paciente["sintomas"] = sintomas

    gravidade = calcular_gravidade_sintomas(sintomas, sinais)
    paciente["gravidade"] = gravidade

    print("\nClassificação de risco:", gravidade)

    adicionar_fila_atendimento(paciente)