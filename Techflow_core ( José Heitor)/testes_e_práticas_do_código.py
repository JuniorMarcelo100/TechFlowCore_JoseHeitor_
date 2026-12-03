"""Testes e práticas do TechFlow Core (ambiente, utils e clean code) reunidos em um só arquivo."""

from utils import validar_texto, validar_prioridade, formatar_cep, limpar_tela

PRAZO_URGENTE = "24 horas"
PRAZO_MEDIO = "3 dias"
PRAZO_BAIXO = "7 dias"

# nível de urgência -> (prioridade, prazo)
REGRAS_URGENCIA = {
    1: (3, PRAZO_URGENTE),
    2: (2, PRAZO_MEDIO),
    3: (1, PRAZO_BAIXO),
}


def testar_ambiente():
    print("Bem-vindo ao TechFlow Core!")
    print("Ambiente Python configurado com sucesso.")
    print("Vamos desenvolver um sistema de gestão de demandas!")

    print("CONTRATO INDIVIDUAL DE COMPROMISSO")
    print("Projeto Integrado: TechFlow Core")

    print("Eu comprometo-me a desenvolver o projeto TechFlow Core com responsabilidade, dedicação e organização, cumprindo os prazos estabelecidos até ao dia 08/12.")

    print("As minhas cinco regras pessoais são:")

    print("""Organização: Manter todos os ficheiros do projeto organizados dentro da pasta techflow_core.
Pontualidade: Respeitar os horários das aulas e cumprir o cronograma de cada etapa.
Concentração: Evitar distrações durante o desenvolvimento do projeto, aproveitando o tempo para aprender e praticar.
Segurança: Guardar diariamente os códigos e ficheiros no Google Drive ou GitHub para evitar perder o progresso.
Comprometimento: Realizar todas as atividades com dedicação, procurar compreender os códigos desenvolvidos e pedir ajuda sempre que encontrar dificuldades.
Meu compromisso: Vou esforçar-me para concluir todas as 14 etapas do TechFlow Core, desenvolver as minhas habilidades em Python e apresentar um projeto funcional na banca final do dia 08/12.""")

    print("Assinatura: José Heitor C. L. Xavier")

    print("Data: 24/11/2026")


def testar_utils():
    for texto in ("Ryan", "", "   "):
        print(validar_texto(texto))

    for prioridade in (1, 2, 3, 4, 0):
        print(validar_prioridade(prioridade))

    for cep in ("12345678", "12345-678", "1234567", "12345abc"):
        print(formatar_cep(cep))

    limpar_tela()

    print("Tela limpa com sucesso!")


def praticar_clean_code():
    total_chamados = int(input("Quantos chamados? "))

    for _ in range(total_chamados):
        nome_chamado = input("Nome do chamado: ")
        nivel_urgencia = int(input("Urgência (1-3): "))

        if nivel_urgencia not in REGRAS_URGENCIA:
            print("Urgência inválida! Digite um valor entre 1 e 3.")
            continue

        prioridade_chamado, prazo_chamado = REGRAS_URGENCIA[nivel_urgencia]

        print(f"{nome_chamado} | Prioridade: {prioridade_chamado} | Prazo: {prazo_chamado}")


if __name__ == "__main__":
    testar_ambiente()
    testar_utils()
    praticar_clean_code()