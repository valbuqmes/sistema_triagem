from datetime import datetime

def criar_estrutura_paciente(nome, idade):
    hora_atual = datetime.now().strftime("%H:%M:%S")

    paciente = {
        "nome": nome,
        "idade": idade,
        "sinais_v": {},
        "sintomas": {},
        "gravidade": None,
        "hora_chegada": hora_atual
    }

    return paciente