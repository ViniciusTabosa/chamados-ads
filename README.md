# **Universidade Federal do Cariri**

 - **Curso:** Análise e Desenvolvimento de Sistemas
 - **Semestre:** 2026.2
 - **Disciplina:** Programação para Web
 - **Discente:** Vinicius Tabosa dos Santos

 - **Projeto:** chamados-ads

      Implementação de uma API REST em Python para gerenciamento de chamados de suporte técnico.


  ## Instalação e execução

  ### Requisitos
  - Python 3.12.3 ou superior.
  - Git 2.56.1 ou superior.
  
  **1. Clone o repositório:**
  ```bash
  git clone https://github.com/ViniciusTabosa/chamados-ads.git
  cd chamados-ads
  ```
  **2. Crie e ative um ambiente virtual (recomendado)**
  
  Linux / macOS:
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  ```  

  Windows(PowerShell):
  ```bash
  python -m venv .venv
  .venv\Scripts\Activate.ps1
  ```

  **3. Instalação de dependências**
  ```bash
  pip install uv
  uv sync --locked
  ```
  
  **4. Execução**
  ```bash
  uv run flask --app app init-db
  uv run flask run
  ```

  **5. No navegador acesse:**  http://localhost:5000/

  O navegador retornará o seguinte JSON:

  !["Retorno da requisição e devtools"](/img/image.png)
  
  **6. Documentação Flasgger:** http://localhost:5000/apidocs/


  ## Endpoints
  - Rota inicial para verificar se a API está funcionando.
  ```
  /
  ```

  - Rota para envio e recebimento de dados através de GET e POST.
  ```
  /chamados
  ```

  - Rota para busca de chamados cadastrados através de um ID do tipo inteiro.
  ```
  /chamados/[ID]
  ```

  Exemplo de chamado cadastrado:
  ```
  {
    "titulo": "Smartphone sem bateria",
    "descricao": "Trocar a bateria do smartphone",
    "solicitante": "Maria",
    "prioridade": "Medio"
  }
  ```
  
  - Rota para editar um chamado cadastrado de acordo com um ID do tipo inteiro.
  ```
  /chamados/[ID]
  ```
  - Rota para excluir um chamado cadastrado de acordo com um ID do tipo inteiro.
  ```
  /chamados/[ID]
  ```

  ID e Status do chamado são atribuídos automaticamente.
