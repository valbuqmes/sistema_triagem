from filas.fila_atendimento import chamar_atendimento


def atender_paciente():

    paciente = chamar_atendimento()

    if not paciente:
        print("Nenhum paciente na fila")
        return

    print("\n===== ATENDIMENTO =====")

    print("Nome:", paciente["nome"])
    print("Idade:", paciente["idade"])
    print("Hora chegada:", paciente["hora_chegada"])
    print("Gravidade:", paciente["gravidade"])

    print("\nSINAIS VITAIS")
    for c, v in paciente["sinais_v"].items():
        print(c, ":", v)

    print("\nSINTOMAS")
    for c, v in paciente["sintomas"].items():
        print(c, ":", v)