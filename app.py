from flask import Flask, request

app = Flask(__name__)

"""
Variáveis para armazenamento (provisório) em memória
"""
chamados = []
proximo = 1

@app.get('/')
def inicio():
  return {
    'mensagem': 'API funcionando'
  }

@app.post('/chamados')
def create_chamados():
  """
  Cria um chamado e retorna o código 200 com o último chamado recém criado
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
  """
  Retorna uma lista com todos os chamados cadastrados
  """
  return chamados

@app.get('/chamados/<int:id_chamado>')
def get_chamado_by_id(id_chamado):
  """
  Busca o chamado cujo ID é recebido na URL
  """

  for chamado in chamados:
    if chamado['id'] == id_chamado:
      return chamado
  return {
    "mensagem": "Chamado nao encontrado"
  }, 404