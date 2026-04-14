from paciente.criar_paciente import criar_estrutura_paciente
from triagem.pre_triagem import pre_triagem
from filas.fila_atendimento_prioridade import adicionar_fila_triagem
from validacao.validacoes import ler_int
from validacao.validacoes import ler_nome


def cadastrar_paciente():

    nome = ler_nome()
    idade = ler_int("Idade: ")
    paciente = criar_estrutura_paciente(nome, idade)
    sintomas, gravidade = pre_triagem()

    paciente["sintomas"] = sintomas
    paciente["gravidade"] = gravidade

    adicionar_fila_triagem(paciente)

    print("\nPaciente cadastrado e enviado para fila de triagem.")