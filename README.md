# 🚗 Produtos API

## 🔧 Sobre o Projeto

Esta é uma **API para cadastro e gerenciamento de produtos automotivos**. Foi desenvolvida como um projeto didático utilizando o framework **FastAPI**, com o objetivo de aplicar boas práticas de desenvolvimento de APIs modernas, assíncronas e performáticas.

Este projeto une duas paixões: **código limpo** e o **universo automotivo** — ideal para oficinas, autopeças ou sistemas ERP simplificados para o setor.

---

## 🛠 Tecnologias Utilizadas

- [FastAPI](https://fastapi.tiangolo.com/) — Web framework moderno, rápido e fácil de usar  
- [SQLAlchemy](https://docs.sqlalchemy.org/en/20/) — ORM para manipulação do banco de dados  
- [Alembic](https://alembic.sqlalchemy.org/en/latest/) — Migrations para o banco  
- [Pydantic](https://docs.pydantic.dev/latest/) — Validação de dados  
- [PostgreSQL](https://www.postgresql.org/) — Banco de dados relacional  
- [Docker](https://www.docker.com/) + [Docker Compose](https://docs.docker.com/compose/) — Ambiente de execução isolado  
- [fastapi-pagination](https://uriyyo-fastapi-pagination.netlify.app/) — Paginação de resultados

---

## 🧱 Modelagem Entidade-Relacionamento (MER)

![MER](/mer.jpg "Modelagem de entidade e relacionamento")

As principais entidades da API são:

- **Produto**
- **Categoria do Produto**
- **Fornecedor**
- **Estoque**

---

## ▶️ Como Executar

Recomenda-se o uso do [pyenv](https://github.com/pyenv/pyenv) para configurar o ambiente Python.

### 1. Ambiente virtual com pyenv

```bash
pyenv virtualenv 3.11.4 produtosapi
pyenv activate produtosapi
pip install -r requirements.txt
```

### 2. Subir o PostgreSQL com Docker

```bash
make run-docker
```

### 3. Criar as migrations

```bash
make create-migrations d="nome_da_migration"
```

### 4. Rodar as migrations no banco

```bash
make run-migrations
```

### 5. Subir a API

```bash
make run
```

Acesse a documentação interativa da API:

👉 [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 🧪 Desafio Final

Para expandir o projeto, foram propostos os seguintes desafios:

- ✅ Adicionar **query parameters** nos endpoints:
  - **Fornecedor**: `nome`, `cpf`

- ✅ Customizar o **retorno das responses** dos endpoints:
  - `GET /fornecedores` deve retornar também:
    - nome
    - estoque
    - categoria_produto

- ✅ Manipular exceções de integridade:
  - Interceptar `sqlalchemy.exc.IntegrityError`
  - Mensagem: _"Já existe um fornecedor cadastrado com o CPF: x"_  
  - `HTTP 303 See Other`

- ✅ Adicionar **paginação** com `fastapi-pagination`:
  - Suporte a `limit` e `offset`

---

## 📚 Referências

- [FastAPI](https://fastapi.tiangolo.com/)
- [Pydantic](https://docs.pydantic.dev/latest/)
- [SQLAlchemy](https://docs.sqlalchemy.org/en/20/)
- [Alembic](https://alembic.sqlalchemy.org/en/latest/)
- [fastapi-pagination](https://uriyyo-fastapi-pagination.netlify.app/)

 1. Criar ambiente virtual com pyenv (opcional, mas recomendado)
bash
Copiar
Editar
pyenv virtualenv 3.11.4 produtosapi
pyenv activate produtosapi
Ou, se não estiver usando pyenv:

bash
Copiar
Editar
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\\Scripts\\activate   # Windows
🔹 2. Instalar dependências do projeto
bash
Copiar
Editar
pip install -r requirements.txt
🔹 3. Subir o PostgreSQL com Docker
bash
Copiar
Editar
make run-docker
Ou, manualmente:

bash
Copiar
Editar
docker-compose up -d
Isso criará um container com PostgreSQL que será usado pela API.

🔹 4. Criar as tabelas com Alembic
bash
Copiar
Editar
make run-migrations
Ou, manualmente:

bash
Copiar
Editar
alembic upgrade head
🔹 5. Rodar a API
bash
Copiar
Editar
make run
Ou, diretamente com Uvicorn:

bash
Copiar
Editar
uvicorn produto_api.main:app --reload
⚠️ O caminho produto_api.main:app deve bater com o nome da pasta principal do seu projeto e com o arquivo onde a instância FastAPI() foi criada (app = FastAPI()).

🔹 6. Acessar a documentação
Abra no navegador:

🔗 http://127.0.0.1:8000/docs

Essa é a interface Swagger onde você pode testar todos os endpoints da sua API visualmente.

🐞 Se algo der errado
Me diga exatamente:

A mensagem de erro

O comando que você executou

Em qual etapa travou

E eu te ajudo a corrigir rapidinho.

Deseja que eu revise o docker-compose.yml e makefile também?









Perguntar ao ChatGPT
