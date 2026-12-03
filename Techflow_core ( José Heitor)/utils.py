import os

PRIORIDADES_VALIDAS = (1, 2, 3)
VALORES_BASE_POR_PRIORIDADE = {1: 150, 2: 250, 3: 350}


# ---------- Apoio interno ----------

def _remover_caracteres(texto, caracteres):
    """Remove de texto todos os caracteres informados em caracteres (str)."""
    for caractere in caracteres:
        texto = texto.replace(caractere, "")
    return texto


# ---------- Terminal ----------

def exibir_cabecalho(titulo):
    """Exibe o título formatado de uma seção no terminal. Recebe titulo (str) e não retorna valor (None)."""
    print(f"\n=== {titulo} ===")


def limpar_tela():
    """Limpa o histórico visual do terminal conforme o sistema operacional. Não recebe parâmetros e retorna None."""
    os.system("cls" if os.name == "nt" else "clear")


# ---------- Validações ----------

def validar_texto(texto):
    """Verifica se o texto não está vazio ou contém apenas espaços. Recebe texto (str) e retorna bool."""
    return bool(texto.strip())


def validar_email(email):
    """Verifica se o e-mail possui estrutura válida com '@' e domínio. Recebe email (str) e retorna bool."""
    if "@" not in email:
        return False

    partes_email = email.split("@")

    if len(partes_email) != 2:
        return False

    usuario, dominio = partes_email

    if not usuario or "." not in dominio:
        return False

    if dominio.startswith(".") or dominio.endswith("."):
        return False

    return True


def validar_prioridade(prioridade):
    """Verifica se a prioridade informada é 1, 2 ou 3. Recebe prioridade (int) e retorna bool."""
    return prioridade in PRIORIDADES_VALIDAS


def validar_cpf(cpf):
    """Verifica se o CPF possui 11 dígitos numéricos."""
    cpf_numerico = _remover_caracteres(cpf, ".- ")

    return len(cpf_numerico) == 11 and cpf_numerico.isdigit()


def validar_telefone(telefone):
    """Verifica se o telefone possui 10 ou 11 dígitos numéricos."""
    telefone_numerico = _remover_caracteres(telefone, "()- ")

    return len(telefone_numerico) in (10, 11) and telefone_numerico.isdigit()


# ---------- Formatação e valores ----------

def formatar_cep(cep):
    """Formata um CEP válido para o padrão 00000-000."""
    cep_numerico = _remover_caracteres(cep, "-. ")

    if len(cep_numerico) == 8 and cep_numerico.isdigit():
        return f"{cep_numerico[:5]}-{cep_numerico[5:]}"

    return None


def valor_prioridade(prioridade):
    """Retorna o valor-base em dólares da prioridade (1, 2 ou 3). Retorna None se for inválida."""
    return VALORES_BASE_POR_PRIORIDADE.get(prioridade)