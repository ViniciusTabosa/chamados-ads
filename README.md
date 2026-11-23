# **Universidade Federal do Cariri**

 - **Curso:** Análise e Desenvolvimento de Sistemas
 - **Semestre:** 2026.2
 - **Disciplina:** Programação para Web
 - **Discente:** Vinicius Tabosa dos Santos

 - **Projeto:** chamados-ads

      Implementação de uma API REST em Python para gerenciamento de chamados de suporte técnico.


  ## Instalação e execução
  **1. Clone o repositório:**
  ```bash
  git clone https://github.com/ViniciusTabosa/chamados-ads.git
  cd chamdos-ads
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
  uv run flask run
  ```

  **5. No navegador acesse:**  http://localhost:5000/

  O navegador retornará o seguinte JSON:

  !["Retorno da requisição e devtools"](/img/image.png)
