from paciente.criar_paciente import criar_estrutura_paciente

def carregar_pacientes_teste():

    pacientes = {}

    p1 = criar_estrutura_paciente("João", 25)
    p1["gravidade"] = "Verde"

    p2 = criar_estrutura_paciente("Maria", 70)
    p2["gravidade"] = "Amarelo"

    p3 = criar_estrutura_paciente("Carlos", 40)
    p3["gravidade"] = "Laranja"

    p4 = criar_estrutura_paciente("Ana", 65)
    p4["gravidade"] = "Azul"

    pacientes["João"] = p1
    pacientes["Maria"] = p2
    pacientes["Carlos"] = p3
    pacientes["Ana"] = p4

    return pacientes