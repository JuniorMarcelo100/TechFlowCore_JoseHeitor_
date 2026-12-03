### Oque é o TechFlow Core?
O TechFlow Core é um sistema de linha de comando para gestão de demandas e problemas dentro de uma empresa. Ele organiza o cadastro, a consulta e o acompanhamento das solicitações, facilitando o trabalho de equipes, principalmente da área de tecnologia
### Oque cada zona de codigo faz?
main.py	- Ponto de entrada. Pede um e-mail válido na abertura, exibe o menu e chama a operação escolhida.
gerenciador_demandas.py	Regras das demandas: cadastrar, listar (todas ou filtradas por prioridade), atualizar o título e excluir. As demandas ficam em memória, numa lista.

utils.py -	Validações e formatações: texto, e-mail, CPF, telefone, prioridade e CEP. Também contém o cabeçalho do terminal, a limpeza de tela e o valor-base de cada prioridade.

integracoes_api.py	- Consulta de CEP (ViaCEP) e da cotação atual do dólar (AwesomeAPI). Pode ser executado sozinho para testar as duas APIs.

testes_gerais.py	- Reúne os testes manuais: ambiente, funções do utils.py e a prática de clean code.
requisitos.md	Requisitos definidos no início do projeto.
### Como executar o TechFlow Core
para executar o TechFlow Core, temos que abrir o terminal do vs code com a pasta TechFlow Core e inserir o comando "python main.py" e então é só seguir as intruções do terminal
### Funcionalidades do TechFlow Core
 Cadastrar demanda, com validação de cada campo e cálculo do valor estimado em reais (valor-base em dólares da prioridade × cotação informada).

Listar todas as demandas ou filtrar por prioridade (1, 2 ou 3).

Atualizar o título de uma demanda.

Excluir uma demanda pelo título.
### Requisitos atendidos: RF e RNF.
Todas as metas de RF e RNF foram atendidas, atingindo-as de forma quantitativa e qualitativa
### Testes: onde estão e qual foi o resultado.
 todos os testes esão na ba TESTES.py, onde todos responderam de forma satisfatória
### Decisões técnicas: CLI, Python e bibliotecas nativas, resumindo o parecer da Etapa 04.
Nesse momento, tivemos que fazer o nosso CLI pelo terminal, mas  vimos que a melhor opção seria um site próprio, mas ele tem sua vantegns, principalmente em relação a velocidade e um sistema leve.