import urllib.request
import urllib.error
import json

TIMEOUT_SEGUNDOS = 10
URL_VIACEP = "https://viacep.com.br/ws/{cep}/json/"
URL_COTACAO_DOLAR = "https://economia.awesomeapi.com.br/json/last/USD-BRL"


def _buscar_json(url):
    """Faz a requisição GET na url e devolve o conteúdo já convertido de JSON."""
    resposta_http = urllib.request.urlopen(url, timeout=TIMEOUT_SEGUNDOS)
    corpo_resposta = resposta_http.read()
    return json.loads(corpo_resposta.decode("utf-8"))


def consultar_cep(cep):
    """Consulta um CEP na API ViaCEP."""

    cep_numerico = cep.replace("-", "").replace(".", "").replace(" ", "")

    if len(cep_numerico) != 8 or not cep_numerico.isdigit():
        print("CEP inválido! Digite 8 números.")
        return None

    try:
        dados_cep = _buscar_json(URL_VIACEP.format(cep=cep_numerico))

        if "erro" in dados_cep:
            print("CEP não encontrado.")
            return None

        return dados_cep

    except urllib.error.URLError:
        print("Erro de conexão com o ViaCEP.")
        return None

    except json.JSONDecodeError:
        print("Erro ao interpretar os dados do ViaCEP.")
        return None


def consultar_cotacao():
    """Consulta a cotação atual do dólar em reais."""

    try:
        dados_cotacao = _buscar_json(URL_COTACAO_DOLAR)

        return float(dados_cotacao["USDBRL"]["bid"])

    except urllib.error.URLError:
        print("Erro de conexão com a AwesomeAPI.")
        return None

    except (json.JSONDecodeError, KeyError, ValueError):
        print("Erro ao interpretar a cotação do dólar.")
        return None


def testar_integracoes():
    """Testa manualmente as duas APIs."""
    print("=== TESTE DE INTEGRAÇÃO COM APIs ===")

    print("\nConsultando CEP...")

    dados_cep = consultar_cep("01001000")

    if dados_cep:
        print("CEP:", dados_cep["cep"])
        print("Logradouro:", dados_cep["logradouro"])
        print("Bairro:", dados_cep["bairro"])
        print("Cidade:", dados_cep["localidade"])
        print("Estado:", dados_cep["uf"])

    print("\nConsultando cotação do dólar...")

    valor_dolar = consultar_cotacao()

    if valor_dolar is not None:
        print(f"Dólar: R$ {valor_dolar:.2f}")


if __name__ == "__main__":
    testar_integracoes()