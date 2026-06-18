# Projeto API E-commerce - P2 Back-end

Este repositório contém a entrega da atividade prática da disciplina de Back-end (P2). A aplicação consiste em uma API desenvolvida com FastAPI para o gerenciamento de produtos de um e-commerce, utilizando PostgreSQL como banco de dados e SQLAlchemy como ORM.

O foco principal do projeto foi garantir a robustez do código através de testes automatizados com Pytest, alcançando uma alta cobertura de testes e utilizando uma estratégia de isolamento transacional.

## Tecnologias Utilizadas

* Python 3.13
* FastAPI
* SQLAlchemy & Psycopg2
* Pydantic (V2)
* Pytest & Pytest-cov
* Docker & Docker Compose

## Estrutura do Projeto

O código foi organizado seguindo boas práticas de arquitetura e separação de responsabilidades dentro da pasta `P2-Back`:
* `api/database.py`: Configuração do banco de dados e sessões.
* `api/models.py`: Modelos de tabela do SQLAlchemy.
* `api/schemas.py`: Esquemas de validação de dados com Pydantic.
* `api/repository.py`: Camada de manipulação de dados (Queries e Commits).
* `main.py`: Inicialização da API e definição das rotas.
* `tests/`: Pasta contendo a suíte de testes automatizados.

---

## Como Executar o Projeto

### 1. Banco de Dados (Docker)
Para subir o banco de dados PostgreSQL configurado especificamente para o ambiente de testes, utilize o Docker Compose:
```bash
docker-compose up -d db_test
