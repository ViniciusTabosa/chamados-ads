# Testes manuais do CRUD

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