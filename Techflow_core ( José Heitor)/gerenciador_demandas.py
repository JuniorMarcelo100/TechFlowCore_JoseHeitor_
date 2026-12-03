from utils import (
    validar_email,
    validar_texto,
    formatar_cep,
    validar_prioridade,
    validar_cpf,
    valor_prioridade,
    validar_telefone,
)

demandas = []


# ---------- Leitura de dados (cada função repete a pergunta até a entrada ser válida) ----------

def _ler_texto_obrigatorio(pergunta, mensagem_erro):
    while True:
        texto = input(pergunta)

        if validar_texto(texto):
            return texto

        print(mensagem_erro)


def _ler_cep():
    while True:
        cep_digitado = input("CEP: ")
        cep_formatado = formatar_cep(cep_digitado)

        if cep_formatado is not None:
            return cep_formatado

        print("CEP inválido! Digite 8 números.")


def _ler_cpf():
    while True:
        cpf = input("CPF: ")

        if validar_cpf(cpf):
            return cpf

        print("CPF inválido! Digite 11 números.")


def _ler_telefone():
    while True:
        telefone = input("Telefone: ")

        if validar_telefone(telefone):
            return telefone

        print("Telefone inválido! Digite um número com 10 ou 11 dígitos.")


def _ler_email():
    while True:
        email = input("E-mail: ")

        if validar_email(email):
            return email

        print("E-mail inválido! Digite novamente.")


def _ler_prioridade():
    while True:
        try:
            prioridade = int(input("Digite a prioridade (1, 2 ou 3): "))

            if validar_prioridade(prioridade):
                return prioridade

            print("Prioridade inválida! Digite 1, 2 ou 3.")

        except ValueError:
            print("Digite apenas números inteiros!")


def _ler_cotacao():
    while True:
        try:
            cotacao = float(input("Digite a cotação atual do dólar (R$): "))

            if cotacao > 0:
                return cotacao

            print("A cotação deve ser maior que zero!")

        except ValueError:
            print("Digite um valor numérico válido!")


# ---------- Busca ----------

def _buscar_demanda_por_titulo(titulo):
    for demanda in demandas:
        if demanda["titulo"] == titulo:
            return demanda

    return None


# ---------- Operações ----------

def cadastrar_demanda():
    print("=== CADASTRO DE DEMANDA ===")

    titulo = _ler_texto_obrigatorio("Título do problema: ", "O título não pode ficar vazio!")
    solicitante = _ler_texto_obrigatorio("Nome do solicitante: ", "O nome do solicitante não pode ficar vazio!")
    cep = _ler_cep()
    cpf = _ler_cpf()
    telefone = _ler_telefone()
    email = _ler_email()
    prioridade = _ler_prioridade()
    valor_base = valor_prioridade(prioridade)
    cotacao = _ler_cotacao()

    valor_estimado_brl = valor_base * cotacao

    nova_demanda = {
        "titulo": titulo,
        "solicitante": solicitante,
        "cep": cep,
        "cpf": cpf,
        "telefone": telefone,
        "prioridade": prioridade,
        "email": email,
        "valor_base": valor_base,
        "cotacao_dolar": cotacao,
        "valor_estimado_brl": valor_estimado_brl,
    }

    demandas.append(nova_demanda)

    print("\nDemanda cadastrada com sucesso!")
    print(f"Valor-base: US$ {valor_base:.2f}")
    print(f"Cotação do dólar: R$ {cotacao:.2f}")
    print(f"Valor estimado: R$ {valor_estimado_brl:.2f}")


def listar_demandas():
    print("\n=== DEMANDAS CADASTRADAS ===")
    print("1 - Todas as demandas")
    print("2 - Filtrar por prioridade")

    opcao_escolhida = input("Escolha uma opção: ")

    if opcao_escolhida == "1":
        prioridade_filtro = None
    elif opcao_escolhida == "2":
        prioridade_filtro = _ler_prioridade()
    else:
        print("Opção inválida!")
        return

    houve_resultado = False

    for demanda in demandas:
        if prioridade_filtro is not None and demanda["prioridade"] != prioridade_filtro:
            continue

        houve_resultado = True
        print(f"Título: {demanda['titulo']}")
        print(f"Prioridade: {demanda['prioridade']}")
        print(f"Valor estimado: R$ {demanda['valor_estimado_brl']:.2f}")
        print("-" * 30)

    if not houve_resultado:
        print("Nenhuma demanda encontrada.")


def atualizar_demanda():
    print("\n=== ATUALIZAR DEMANDA ===")

    titulo_procurado = input("Digite o título da demanda: ")
    demanda = _buscar_demanda_por_titulo(titulo_procurado)

    if demanda is None:
        print("Demanda não encontrada.")
        return

    demanda["titulo"] = input("Digite o novo título: ")
    print("Demanda atualizada com sucesso!")


def excluir_demanda():
    print("\n=== EXCLUIR DEMANDA ===")

    titulo_procurado = input("Digite o título da demanda que deseja excluir: ")
    demanda = _buscar_demanda_por_titulo(titulo_procurado)

    if demanda is None:
        print("Demanda não encontrada.")
        return

    demandas.remove(demanda)
    print("Demanda excluída com sucesso!")