from filas.fila_atendimento_prioridade import adicionar_fila_triagem
from testes.criar_paciente_teste import carregar_pacientes_teste


def carregar_pacientes_fila():

    pacientes = carregar_pacientes_teste()

    for p in pacientes.values():
        adicionar_fila_triagem(p)

    print("\nPacientes carregados na fila de triagem.")