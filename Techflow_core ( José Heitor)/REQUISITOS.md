# TECHFLOW CORE
## Documento de Requisitos

### 1. Identificação e objetivo

**Nome do projeto:** TechFlow Core

**Objetivo:** 
### 2. Requisitos Funcionais

**RF001 — Cadastro de demandas:** 
O sistema deverá permitir cadastrar novas demandas, registrando ID, título do problema, nome do solicitante, prioridade, CEP, cidade e status.

**RF002 — Listagem de demandas:**
O sistema deverá listar todas as demandas cadastradas, exibindo ID, título, solicitante, prioridade, cidade e status.

**RF003 — Busca de demandas:**
O sistema deverá permitir localizar uma demanda pelo seu ID único, exibindo seus dados quando encontrada.

**RF004 — Atualização de status:**
O sistema deverá permitir atualizar o status de uma demanda, utilizando seu ID.

**RF005 — Exclusão de demandas:**
O sistema deverá permitir excluir uma demanda pelo ID, solicitando confirmação antes de efetivar a exclusão.

**RF006 — Integrações externas:**
O sistema deverá consultar endereços por CEP utilizando a API ViaCEP e consultar a cotação USD-BRL utilizando a AwesomeAPI.
### 3. Requisitos Não Funcionais

**RNF001 — Integridade e validação dos dados:**
O sistema deverá validar os campos obrigatórios antes de permitir o cadastro de uma demanda. Caso existam informações ausentes, deverá informar quais campos precisam ser preenchidos.

**RNF002 — Segurança e privacidade:**
O sistema deverá armazenar somente os dados necessários para o atendimento das demandas, evitando a coleta de informações pessoais desnecessárias e protegendo os registros contra alterações indevidas.

**RNF003 — Usabilidade:**
O sistema deverá apresentar uma interface CLI simples, intuitiva e organizada, com menus claros, instruções para cada operação, mensagens compreensíveis de sucesso e erro e possibilidade de retornar ao menu principal.

**RNF004 — Desempenho:**
O sistema deverá executar operações internas de cadastro, busca, atualização e listagem de até 500 demandas sem demora perceptível. Consultas externas deverão tratar adequadamente possíveis atrasos de conexão.

**RNF005 — Confiabilidade:**
O sistema deverá tratar entradas inválidas, impedir registros duplicados e lidar com falhas de conexão externa sem encerrar inesperadamente sua execução, apresentando mensagens claras ao usuário.