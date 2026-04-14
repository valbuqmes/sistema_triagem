def ler_int(numero):
    while True:
        try:
            return int(input(numero))
        except ValueError:
            print("Digite um número inteiro válido.")


def ler_float(numero):
    while True:
        try:
            return float(input(numero))
        except ValueError:
            print("Digite um número válido.")


def ler_opcao(opcoes, opcoes_validas):
    while True:
        valor = input(opcoes)
        if valor in opcoes_validas:
            return valor
        print(f"Opção inválida. Escolha entre {opcoes_validas}")


def ler_intervalo(numero, minimo, maximo):
    while True:
        try:
            valor = int(input(numero))
            if minimo <= valor <= maximo:
                return valor
            else:
                print(f"Digite um valor entre {minimo} e {maximo}")
        except ValueError:
            print("Digite um número válido.")

def ler_nome():
    while True:
        nome = input("Nome: ").strip()
        if nome:
            return nome
        print("Nome não pode ser vazio.")