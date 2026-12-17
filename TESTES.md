# Testes manuais do CRUD

## Entrega 03
**Passo 1: Listar ser registros**
- Operação executada.

  Executar a rota GET /chamados.

- Resultado esperado.
  
  Lista vazia.

- Status e resultado observados.

  Código 200 e uma lista vazia.

- Indicação de sucesso ou falha.
  
  Código 200 para sucesso

**Passo 2: Cadastrar dois chamados diferentes**
- Operação executada.
  
  Na rota POST /chamados:

  Cadastrar o primeiro chamado
  ```
  {
    "descricao": "Impressora não encontra a Wi-Fi",
    "prioridade": "media",
    "solicitante": "Ana",
    "titulo": "Impressora sem rede"
  }
  ```
  Cadastrar o segundo chamado
  ```
  {
    "descricao": "Smartphone com a tela quebrado",
    "prioridade": "baixa",
    "solicitante": "Joao",
    "titulo": "Smartphone quebrado"
  }
  ```

- Resultado esperado.
  
  Código 201 e o primeiro chamado com id = 1 e "status": "aberto".
  Código 201 e o primeiro chamado com id = 2 e "status": "aberto".

- Status e resultado observados.

  Código 201 e o primeiro chamado com "id": 1 e "status": "aberto".
  Código 201 e o primeiro chamado com "id": 2 e "status": "aberto".

- Indicação de sucesso ou falha.

  Codigo 201 para Sucesso.

**Passo 3: Listar os chamados**
- Operação executada.

  Executar a rota GET /chamados.

- Resultado esperado.
  
  Lista com os dois chamados cadastrados.

- Status e resultado observados.

  Código 200 e lista com os dois chamados cadastrados.

- Indicação de sucesso ou falha.

  Código 200 para Sucesso.

**Passo 4: Consultar cada chamado pelo ID**
- Operação executada.

  Executar a rota GET /chamados/1.
  Executar a rota GET /chamados/2.

- Resultado esperado.

  JSON com o chamado 1.
  JSON com o chamado 2.

- Status e resultado observados.
  
  Código 200 e retornou o chamado de ID 1.
  Código 200 e retornou o chamado de ID 2.

- Indicação de sucesso ou falha.

  Código 200 para Sucesso.
  Código 204 para Falha.

**Passo 5: Atualizar o primeiro chamado**
- Operação executada.

  Executar a rota PUT /chamados/1 com o seguinte JSON:
  ```
  {
    "descricao": "Impressora não encontra a Wi-Fi",
    "id": 1,
    "prioridade": "media",
    "solicitante": "Ana",
    "status": "em_andamento",
    "titulo": "Impressora sem rede"
  }
  ```

- Resultado esperado.

  Código 200 retornando o chamado editado.
  
- Status e resultado observados.

  Código 200 e o chamado editado com sucesso.  

- Indicação de sucesso ou falha.

  Código 200 para Sucesso.
  Código 404 para Falha.

**Passo 6: Consultar os dois chamados novamente**
- Operação executada.

  Executar a rota GET /chamados

- Resultado esperado.

  Lista com os dois chamados e  o primeiro chamado apresentando "status": "em_andamento"

- Status e resultado observados.

  Código 200 e lista com os dois chamados e  o primeiro chamado apresentando "status": "em_andamento"

- Indicação de sucesso ou falha.

  Código 200 para Sucesso.

**Passo 7: Excluir o primeiro chamado**
- Operação executada.

  Executar a rota DELETE /chamados/1

- Resultado esperado.

  Chamado de ID 1 excluído e de retorno somente o código 204.

- Status e resultado observados.

  Código 204.
  
- Indicação de sucesso ou falha.

  Código 204 para Sucesso.
  Código 404 para Falha.

**Passo 8: Consultar o chamado excluído**
- Operação executada.

  Executar a rota GET /chamados/1

- Resultado esperado.

  Código 404 para chamado não encontrado.

- Status e resultado observados.

  Código 404 Error: NOT FOUND e JSON com "mensagem": "Chamado nao encontrado".

- Indicação de sucesso ou falha.

  Código 200 para Sucesso.
  Código 404 para Falha.


**Passo 9: Listar novamente**
- Operação executada.

  Executar a rota GET /chamados  

- Resultado esperado.
  
  Lista com o chamado de ID 2.

- Status e resultado observados.

  Código 200 e lista com o chamado de ID 2.

- Indicação de sucesso ou falha.

  Código 200 para Sucesso.

**Passo 10: Atualizar e excluir um ID inexistente**
- Operação executada.
  
  Executar a rota PUT /chamado/3 com o seguinte JSON:
  ```
  {
    "descricao": "Notebook não entra no SO",
    "id": 1,
    "prioridade": "baixa",
    "solicitante": "Mario",
    "status": "em_andamento",
    "titulo": "Notebook sem boot"
  }
  ```
  Executar a rota DELETE /chamados/3.

- Resultado esperado.
  
  Código 404 para chamado não encontrado para as duas rotas executadas.

- Status e resultado observados.

  Rota PUT: Código 404 Error: NOT FOUND e JSON com "mensagem": "Chamado nao encontrado".
  Rota DELETE: Código 404 Error: NOT FOUND e JSON com "mensagem": "Chamado nao encontrado".

- Indicação de sucesso ou falha.

  Código 204 para Sucesso.
  Código 404 para Falha.


## Entrega 04
**Cadastro de um chamado**
- Operação executada.

  Executar rota POST /chamados com o seguinte JSON:
  ```
  {
    "descricao": "Impressora com o display quebrado",
    "prioridade": "alta",
    "solicitante": "José",
    "status": "aberto",
    "titulo": "Impressora sem tela"
  }
  ```

- Resultado esperado.

  Código 201 e o chamado cadastrado no banco de dados

- Status e resultado observados.

  Código 201.
  O chamado foi cadastrado com o id 7, retornou a mensagem "Chamado criado" e foi cadastrado corretamente no banco de dados.

- Indicação de sucesso ou falha.

  Código 201 para sucesso.

**Atualização do chamado**
- Operação executada.

  Executar rota PUT /chamados/7 com o seguinte JSON:
  ```
  {
    "descricao": "Impressora com o display quebrado e sem botão",
    "prioridade": "alta",
    "solicitante": "José Silva",
    "status": "fechado",
    "titulo": "Impressora sem tela"
  }
  ```

- Resultado esperado.

  Código 200 e o registro no banco de dados atualizado.

- Status e resultado observados.

  Código 200.
  A API retornou o chamado que foi atualizado e no banco, o registro foi atualizado.

- Indicação de sucesso ou falha.

  Código 200 para sucesso.
  Código 404 para falha.

**Exclusão do chamado**
- Operação executada.

  Executar rota DELETE /chamados/7

- Resultado esperado.

  Código 204 e o registro no banco de dados sumir.

- Status e resultado observados.

  Código 204 e o registro no banco de dados foi excluído.

- Indicação de sucesso ou falha.

  Código 204 para sucesso.
  Código 404 para falha.

**Integridade dos demais chamados**
- Operação executada.

  Executar rota GET /chamados

- Resultado esperado.

  Código 200 e o os registros que estavam no banco antes do cadastro do chamado de id 7.

- Status e resultado observados.

  Código 200 e o chamado que estava cadastrado antes do chamado de id 7.

- Indicação de sucesso ou falha.

  Código 200 para sucesso.

**Teste de consulta**
- Operação executada.

  Executar rota GET /chamados/6.

- Resultado esperado.

  Código 200 e com o chamado de id 6 retornado.

- Status e resultado observados.

  Código 200 e foi retornado o chamado de id 6.

- Indicação de sucesso ou falha.

  Código 200 para sucesso.
  Código 404 para falha.
