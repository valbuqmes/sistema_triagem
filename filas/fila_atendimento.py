fila_atendimento = []


def prioridade_valor(cor):
    if cor == "Vermelho":
        return 5
    elif cor == "Laranja":
        return 4
    elif cor == "Amarelo":
        return 3
    elif cor == "Verde":
        return 2
    else:
        return 1


def adicionar_fila_atendimento(paciente):
    fila_atendimento.append(paciente)

    for i in range(len(fila_atendimento)):
        for j in range(len(fila_atendimento)-1):
            if prioridade_valor(fila_atendimento[j+1]["gravidade"]) > prioridade_valor(fila_atendimento[j]["gravidade"]):
                fila_atendimento[j], fila_atendimento[j+1] = fila_atendimento[j+1], fila_atendimento[j]#troca da valores


def chamar_atendimento():
    if not fila_atendimento:
        print("Fila vazia")
        return None

    return fila_atendimento.pop(0)