TECHFLOW CORE
Matriz de Testes Funcionais — Versão Beta (Etapa 12)

Responsável: José Heitor Cordeiro de Lima Xavier
Projeto: Sistema de Gestão de Demandas
Data de execução: 03/12/2026
Como executar: python main.py

1. Regras gerais de execução
Cada caso foi executado em uma execução nova do python main.py, pois as demandas ficam apenas em memória.
O e-mail inicial solicitado pelo main.py é sempre ti@empresa.com.
Após cada operação, o programa pede Pressione ENTER para continuar....
Valores-base por prioridade (valor_prioridade() em utils.py): prioridade 1 = US$ 150, prioridade 2 = US$ 250, prioridade 3 = US$ 350.
Fórmula: valor_estimado_brl = valor_base × cotação.
2. Casos de teste
ID	Funcionalidade	Entrada	Resultado esperado	Resultado obtido	Status
CT-01	Cadastro de demanda (sucesso)	E-mail inicial: ti@empresa.com
Menu: 1
Título: Trocar servidor de backup
Solicitante: Ana Souza
CEP: 01001000
CPF: 12345678901
Telefone: 81987654321
E-mail: ti@empresa.com
Prioridade: 2
Cotação: 5.00	Demanda cadastrada com sucesso!
Valor-base: US$ 250.00
Cotação do dólar: R$ 5.00
Valor estimado: R$ 1250.00
CEP armazenado como 01001-000.	Conforme o esperado.	Aprovado
CT-02	Cadastro com título vazio	E-mail inicial: ti@empresa.com
Menu: 1
Título: (só Enter)
Título (2ª tentativa): Trocar servidor de backup
Solicitante: Ana Souza
CEP: 01001000
CPF: 12345678901
Telefone: 81987654321
E-mail: ti@empresa.com
Prioridade: 1
Cotação: 5.00
Depois: Menu 2 → opção 1	1. Exibe O título não pode ficar vazio! e pergunta o título de novo, sem avançar para o solicitante.
2. Cadastro segue: Valor-base: US$ 150.00, Valor estimado: R$ 750.00.
3. A listagem mostra somente uma demanda, sem registro de título vazio.	Conforme o esperado.	Aprovado
CT-03	Cadastro com e-mail inválido	E-mail inicial: ti@empresa.com
Menu: 1
Título: Revisar firewall
Solicitante: Carlos Lima
CEP: 01001000
CPF: 12345678901
Telefone: 81987654321
E-mail: usuario_sem_arroba.com
E-mail (2ª tentativa): ti@empresa.com
Prioridade: 3
Cotação: 5.20
Depois: Menu 2 → opção 1	1. Exibe E-mail inválido! Digite novamente. e pergunta o e-mail de novo, sem avançar para a prioridade.
2. Cadastro segue: Valor-base: US$ 350.00, Cotação do dólar: R$ 5.20, Valor estimado: R$ 1820.00.
3. A listagem mostra somente uma demanda (Revisar firewall, prioridade 3, R$ 1820.00).	Conforme o esperado.	Aprovado
CT-04	Cadastro com prioridade fora do intervalo	E-mail inicial: ti@empresa.com
Menu: 1
Título: Atualizar catálogo
Solicitante: Marina Alves
CEP: 01001000
CPF: 12345678901
Telefone: 81987654321
E-mail: comercial@empresa.com
Prioridade: 9
Prioridade (2ª tentativa): 2
Cotação: 5.00
Depois: Menu 2 → opção 1	1. Exibe Prioridade inválida! Digite 1, 2 ou 3. e pergunta a prioridade de novo, sem avançar para a cotação.
2. Cadastro segue: Valor-base: US$ 250.00, Valor estimado: R$ 1250.00.
3. A listagem mostra somente uma demanda (Atualizar catálogo, prioridade 2, R$ 1250.00).	Conforme o esperado.	Aprovado
CT-05	Listagem filtrada por prioridade	E-mail inicial: ti@empresa.com
Cadastro A: Menu 1 → Título Trocar servidor de backup, Solicitante Ana Souza, CEP 01001000, CPF 12345678901, Telefone 81987654321, E-mail ti@empresa.com, Prioridade 2, Cotação 5.00
Cadastro B: Menu 1 → Título Revisar firewall, Solicitante Carlos Lima, CEP 01001000, CPF 12345678901, Telefone 81987654321, E-mail ti@empresa.com, Prioridade 3, Cotação 5.20
Depois: Menu 2 → opção 2 → prioridade 3	A listagem exibe apenas a demanda B:
Título: Revisar firewall
Prioridade: 3
Valor estimado: R$ 1820.00
A demanda A (prioridade 2) não aparece.	Conforme o esperado.	Aprovado
CT-06	Filtro por prioridade sem resultados	E-mail inicial: ti@empresa.com
Cadastro: Menu 1 → Título Trocar servidor de backup, Solicitante Ana Souza, CEP 01001000, CPF 12345678901, Telefone 81987654321, E-mail ti@empresa.com, Prioridade 2, Cotação 5.00
Depois: Menu 2 → opção 2 → prioridade 1	Exibe Nenhuma demanda encontrada. e nenhuma demanda é listada (a única cadastrada tem prioridade 2).	Conforme o esperado.	Aprovado
CT-07	Atualizar demanda inexistente	E-mail inicial: ti@empresa.com
Menu: 3
Título da demanda: Demanda fantasma	Exibe Demanda não encontrada. e volta ao menu após o ENTER, sem encerrar o programa.	Conforme o esperado.	Aprovado
CT-08	Excluir demanda inexistente	E-mail inicial: ti@empresa.com
Menu: 4
Título da demanda: Demanda fantasma	Exibe Demanda não encontrada. e volta ao menu após o ENTER, sem encerrar o programa.	Conforme o esperado.	Aprovado
CT-09	Opção inválida no menu	E-mail inicial: ti@empresa.com
Menu: 7	Exibe Opção inválida! e volta ao menu após o ENTER, sem encerrar o programa.	Conforme o esperado.	Aprovado
3. Resumo da execução
Total de casos	Aprovados	Reprovados	Taxa de aprovação
9	9	0	100%

Bugs encontrados na execução: nenhum.

4. Declaração de Code Freeze

Declaro o Code Freeze da versão Beta do TechFlow Core em 03/12/2026. A partir deste ponto, nenhuma funcionalidade nova será adicionada e o código só será alterado para correção de falhas críticas identificadas antes da Banca Final de 08/12/2026.

Arquivos congelados: main.py, gerenciador_demandas.py, utils.py, integracoes_api.py.

Responsável: José Heitor C. L. Xavier