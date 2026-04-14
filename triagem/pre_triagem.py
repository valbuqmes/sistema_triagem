from triagem.classificao_cor import classificar_cor
from validacao.validacoes import ler_intervalo

def pre_triagem():
    print("\n===== PRÉ-TRIAGEM =====")

    sintomas = {}

    print("Respiração:")
    print("1-Normal | 2-Rápida | 3-Falta de ar")
    respiracao = ler_intervalo("Escolha: ", 1,3)
    sintomas["respiracao"] = respiracao

    print("\nDor:")
    print("1-Sem dor | 2-Dor moderada | 3-Dor intensa")
    dor = ler_intervalo("Escolha: ", 1,3)
    sintomas["dor"] = dor

    print("\nConsciência:")
    print("1-Normal | 2-Confuso | 3-Inconsciente")
    consciencia = ler_intervalo("Escolha: ", 1,3)
    sintomas["consciencia"] = consciencia

    # calcular o mais grave
    maior = respiracao
    if dor > maior:
        maior = dor
    if consciencia > maior:
        maior = consciencia

    gravidade = classificar_cor(maior)

    return sintomas, gravidade