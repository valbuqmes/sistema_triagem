fila_prioritaria = []
fila_normal = []
vez_prioritaria = True


def adicionar_fila_triagem(paciente):
    if paciente["idade"] > 60:
        fila_prioritaria.append(paciente)
    else:
        fila_normal.append(paciente)


def chamar_para_triagem():
    global vez_prioritaria

    if not fila_prioritaria and not fila_normal:
        print("Filas vazias")
        return None

    paciente = None
    #alternancia das filas
    if vez_prioritaria:
        if fila_prioritaria:#pega o primeiro da prioritaria
            paciente = fila_prioritaria.pop(0)
        else:#se nao, pega da fila normal
            paciente = fila_normal.pop(0)
    else:#da fila normal, so que o inverso
        if fila_normal:
            paciente = fila_normal.pop(0)
        else:
            paciente = fila_prioritaria.pop(0)
    #fica trocando True e False, aqui que inverte a vez
    vez_prioritaria = not vez_prioritaria

    return paciente

def exibir_filas():

    print("\n===== FILA PRIORITÁRIA =====")

    for p in fila_prioritaria:
        print(p["nome"], "-", p["idade"], "-", p["gravidade"])

    print("\n===== FILA NORMAL =====")

    for p in fila_normal:
        print(p["nome"], "-", p["idade"], "-", p["gravidade"])