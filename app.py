from flask import Flask, request, jsonify
from flasgger import Swagger
from pathlib import Path
from db import init_app, get_db
import sqlite3

app = Flask(__name__)

Path(app.instance_path).mkdir(parents=True, exist_ok=True)
app.config['DATABASE'] = str(Path(app.instance_path) / 'chamados.sqlite')

init_app(app)

swagger = Swagger(app, template={
  "swagger": "2.0",
  "info": {
    "title": "API de Chamados",
    "description": "API RESTful da disciplina de Programação para Web",
    "version": "0.1"
  }
})

def validar_dados(dados, campos):
  if not isinstance(dados, dict):
    return "Envie um objeto JSON"
  for campo in campos:
    valor = dados.get(campo)
    if not isinstance(valor, str) or not valor.strip():
      return f'O campo {campo} deve ser preenchido.'
  return None
  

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

  dados = request.get_json()

  erro = validar_dados(dados, ('titulo', 'descricao', 'solicitante', 'prioridade',))

  if erro:
    return {'mensagem': erro}, 400

  db = get_db()
  with db:
    cursor = db.execute('INSERT INTO chamados (titulo, descricao, solicitante, prioridade) VALUES (?, ?, ?, ?)', (dados['titulo'].strip(), dados['descricao'].strip(), dados['solicitante'].strip(), dados['prioridade'].strip()))

    chamado = db.execute('SELECT * FROM chamados WHERE id = ?', (cursor.lastrowid,)).fetchone()

  return {
    'mensagem': 'Chamado criado',
    'chamado': dict(chamado)
  }, 201

@app.get('/chamados')
def get_chamados():
  """Retorna todos os chamados
      Retorna uma lista com todos os chamados cadastrados
      ---
      responses:
        200:
          description: JSON com uma lista de chamados cadastrados       
      """

  db = get_db()
  try:
    cursor = db.cursor()
    chamados = cursor.execute('SELECT * FROM chamados').fetchall()
    return jsonify([dict(row) for row in chamados]), 200
  
  except sqlite3.Error:
    return jsonify({'mensagem': 'Nenhum chamado encontrado'}), 404
  
  finally:
    db.close()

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

  db = get_db()
  try:
    cursor = db.cursor()
    chamado = cursor.execute('SELECT * FROM chamados WHERE id = ?', (id_chamado,)).fetchone()
    if chamado:
      return jsonify(dict(chamado)), 200
    return {
      'mensagem': 'Chamado nao encontrado'
    }, 404 
  except sqlite3.Error:
    return jsonify({'erro': 'Chamado nao encontrado'}), 404
  
  finally:
    db.close()
  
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

  dados = request.get_json()
  
  erro = validar_dados(dados, ('titulo', 'descricao', 'solicitante', 'prioridade', 'status'))

  if erro:
    print()
    return {'mensagem': erro}, 400

  db = get_db()

  try:
    db.execute(
      'UPDATE chamados SET titulo = ?, descricao = ?, solicitante = ?, prioridade = ?, status = ? WHERE id = ?',
        (dados['titulo'].strip(), dados['descricao'].strip(), dados['solicitante'].strip(), dados['prioridade'].strip(), dados['status'].strip(), id_chamado)
    )

    db.commit()

    chamado = db.execute('SELECT * FROM chamados WHERE id = ?', (id_chamado,)).fetchone()

    return dict(chamado), 200
  
  except:
    return {
      "mensagem": "Chamado nao encontrado"
    }, 404 

  finally:
    db.close()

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

  db = get_db()

  try:
    cursor = db.execute(
      'DELETE FROM chamados WHERE id = ?',
      (id_chamado,)
    )
    db.commit()

    if cursor.rowcount == 0:
      return {
        "mensagem": "Chamado nao encontrado"
      }, 404 
    
    return '', 204

  finally:
    db.close()