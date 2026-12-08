from flask import Flask, request
from flasgger import Swagger

app = Flask(__name__)
swagger = Swagger(app, template={
  "swagger": "2.0",
  "info": {
    "title": "API de Chamados",
    "description": "API RESTful da disciplina de Programação para Web",
    "version": "0.1"
  }
})

"""
Variáveis para armazenamento (provisório) em memória
"""
chamados = []
proximo = 1

@app.get('/')
def inicio():
  """Verifica a execução da API
      Rota que verifica se a API está em execução
      ---
      responses:
        200:
          description: Retorna a mensagem 'API funcionando'
      """
  
  return {
    'mensagem': 'API funcionando'
  }

@app.post('/chamados')
def create_chamados():
  """Criar novo chamado
    Cria um chamado e retorna o código 200 com o último chamado recém criado
    ---
    parameters:
      - name: dados
        in: body
        required: true
        schema:
          type: object
          required: [titulo, descricao, solicitantem, prioridade]
          properties:
            titulo:
              type: string
              example: Impressora sem rede
            descricao:
              type: string
              example: Impressora não encontra a Wi-Fi
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
    responses:
      201:
        description: JSON do chamado criado        
    """

  global chamados
  global proximo
  
  chamado = request.get_json()

  chamado['id'] = proximo
  chamado['status'] = 'aberto'

  proximo += 1

  chamados.append(chamado)
  
  return chamado, 201

@app.get('/chamados')
def get_chamados():
  """Retorna todos os chamados
      Retorna uma lista com todos os chamados cadastrados
      ---
      responses:
        200:
          description: JSON com uma lista de chamados cadastrados       
      """
  
  return chamados

@app.get('/chamados/<int:id_chamado>')
def get_chamado_by_id(id_chamado):
  """Retorna um chamado da lista
      Retorna o chamado de acordo com o ID requisitado
      ---
      parameters:
        - name: id_chamado
          in: path
          type: integer
          required: true
          description: ID do chamado
      responses:
        200:
          description: JSON com o chamado requisitado pelo ID
        404:
          description: Chamado nao encontrado 
  """
  
  for chamado in chamados:
    if chamado['id'] == id_chamado:
      return chamado
  return {
    "mensagem": "Chamado nao encontrado"
  }, 404

@app.put('/chamados/<int:id_chamado>')
def update_chamado(id_chamado):
  """Editar chamado
      Rota que edita um chamado a partir de um ID e retorna o código 200 com o JSON do chamado editado
      ---
      parameters:
        - name: id_chamado
          in: path
          type: integer
          required: true
          description: ID do chamado
        - name: dados
          in: body
          required: true
          schema:
            type: object
            required: [titulo, descricao, solicitantem, prioridade, status]
            properties:
              titulo:
                type: string
                example: Impressora sem rede
              descricao:
                type: string
                example: Impressora não encontra a Wi-Fi
              solicitante:
                type: string
                example: Ana
              prioridade:
                type: string
                example: media
              status:
                type: string
                example: em_andamento
      responses:
        200:
          description: JSON do chamado editado        
        404:
          description: Chamado nao encontrado
      """
  for indice, chamado in enumerate(chamados):
    if chamado['id'] == id_chamado:
      dados = request.get_json()
      dados['id'] = id_chamado

      chamados[indice] = dados
      return chamados[indice], 200

  return {
      "mensagem": "Chamado nao encontrado"
  }, 404  

@app.delete('/chamados/<int:id_chamado>')
def delete_chamado(id_chamado):
  """Exclui um chamado
      Exclui um chamado de acordo com o ID requisitado
      ---
      parameters:
        - name: id_chamado
          in: path
          type: integer
          required: true
          description: ID do chamado
      responses:
        204:
          description: Chamado excluido
        404:
          description: Chamado nao encontrado
  """
  for indice, chamado in enumerate(chamados):
    if chamado['id'] == id_chamado:
      chamados.pop(indice)

      return {}, 204
  return {
        "mensagem": "Chamado nao encontrado"
    }, 404 
