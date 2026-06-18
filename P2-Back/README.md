# API de Gerenciamento de Produtos - E-commerce (FastAPI + PostgreSQL + Pytest)

Este repositório contém a entrega da atividade prática integrando FastAPI, SQLAlchemy e isolamento transacional de testes contra um banco de dados real rodando no Docker.

## 🚀 Como Executar o Banco de Dados de Teste

Certifique-se de ter o Docker e o Docker Compose ativos na máquina.

1. Para subir o container isolado de testes (`db_test`), execute:
```bash
docker-compose up -d db_test