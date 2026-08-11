# Hemogestão 🩸

Um sistema web completo para a gestão de hemocentros e bancos de sangue, desenvolvido com foco na organização do estoque e facilidade no cadastro de doadores.

## 🚀 Funcionalidades
* **Gestão de Doadores:** Cadastro de informações de contato e tipo sanguíneo.
* **Controle de Estoque Inteligente:** Registro de entradas e saídas utilizando a lógica FIFO (First In, First Out), garantindo o uso das bolsas mais antigas primeiro.
* **Gestão de Equipe:** Criação e listagem de usuários do sistema.

## 🛠️ Tecnologias Utilizadas
* **Backend:** Python e Flask
* **Banco de Dados:** MySQL
* **Frontend:** HTML e CSS

## ⚙️ Como executar o projeto localmente
1. Clone este repositório.
2. Crie um banco de dados no MySQL chamado `hemogestao_db`.
3. Adicione suas credenciais do banco no arquivo `app.py`.
4. Instale as dependências executando: `pip install -r requirements.txt` (ou instale o Flask e o mysql-connector-python manualmente).
5. Inicie o servidor com: `python app.py`
6. Acesse `http://localhost:5000` no seu navegador.
