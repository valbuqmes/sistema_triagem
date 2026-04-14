from atendimento.cadastrar_paciente import cadastrar_paciente
from triagem.triagem import realizar_triagem
from atendimento.atendimento import atender_paciente
#from testes.carregar_filas import carregar_pacientes_fila
from filas.fila_atendimento_prioridade import exibir_filas
from validacao.validacoes import ler_opcao
def menu():

    while True:

        print("\n===== SISTEMA HOSPITAL =====")

        print("1 - Cadastrar paciente")
        print("2 - Realizar triagem")
        print("3 - Atender paciente")
        print("4 - Exibir fila de triagem")
        print("0 - Sair")

        op = ler_opcao("Escolha: ", ["1","2","3","4","5","0"])

        if op == "1":

            cadastrar_paciente()

        elif op == "2":
            realizar_triagem()

        elif op == "3":
            atender_paciente()
        
        elif op == "4":

            exibir_filas()
        elif op == "0":
            break
        else:
            print("Opção inválida")


menu()