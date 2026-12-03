import gerenciador_demandas
from utils import exibir_cabecalho, limpar_tela, validar_email


def solicitar_email_inicial():
    """Pede um e-mail na abertura do sistema até que seja válido."""
    email = input("Digite um e-mail: ")

    while not validar_email(email):
        print("E-mail inválido! Tente novamente.")
        email = input("Digite um e-mail: ")

    print("E-mail válido!")


def exibir_menu():
    """Exibe as opções principais do sistema."""
    limpar_tela()
    exibir_cabecalho("TECHFLOW CORE")

    print("1 - Cadastrar demanda")
    print("2 - Listar demandas")
    print("3 - Atualizar demanda")
    print("4 - Excluir demanda")
    print("0 - Sair")


def processar_opcao():
    """Executa a operação escolhida no menu. Retorna False quando o usuário escolhe sair."""
    opcao_escolhida = input("Escolha uma opção: ")

    if opcao_escolhida == "1":
        gerenciador_demandas.cadastrar_demanda()
    elif opcao_escolhida == "2":
        gerenciador_demandas.listar_demandas()
    elif opcao_escolhida == "3":
        gerenciador_demandas.atualizar_demanda()
    elif opcao_escolhida == "4":
        gerenciador_demandas.excluir_demanda()
    elif opcao_escolhida == "0":
        print("Encerrando o TechFlow Core.")
        return False
    else:
        print("Opção inválida!")

    return True


def main():
    exibir_cabecalho("TechFlow Core")
    solicitar_email_inicial()

    while True:
        exibir_menu()

        if not processar_opcao():
            break

        input("\nPressione ENTER para continuar...")


if __name__ == "__main__":
    main()