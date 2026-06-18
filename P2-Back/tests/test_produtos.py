import pytest

def test_listar_produtos_vazio(client):
    response = client.get("/produtos")
    assert response.status_code == 200
    assert response.json() == []

def test_criar_produto_sucesso(client):
    payload = {"nome": "Mouse Vertical Ergonômico", "preco": 289.90, "estoque": 12, "ativo": True}
    response = client.post("/produtos", json=payload)
    assert response.status_code == 201
    assert response.json()["id"] is not None

def test_criar_e_verificar_na_listagem(client):
    client.post("/produtos", json={"nome": "Cadeira Office", "preco": 1200.00})
    response = client.get("/produtos")
    assert len(response.json()) == 1

def test_buscar_produto_por_id_sucesso(client, produto_existente):
    response = client.get(f"/produtos/{produto_existente['id']}")
    assert response.status_code == 200
    assert response.json()["nome"] == "Teclado Mecânico Premium"

def test_buscar_produto_inexistente(client):
    response = client.get("/produtos/99999")
    assert response.status_code == 404

def test_deletar_produto_sucesso(client, produto_existente):
    response = client.delete(f"/produtos/{produto_existente['id']}")
    assert response.status_code == 204

def test_deletar_e_confirmar_remocao(client, produto_existente):
    pid = produto_existente['id']
    client.delete(f"/produtos/{pid}")
    response = client.get(f"/produtos/{pid}")
    assert response.status_code == 404

def test_deletar_produto_inexistente(client):
    response = client.delete("/produtos/88888")
    assert response.status_code == 404

@pytest.mark.parametrize("payload_invalido", [
    {"nome": "   ", "preco": 10.0},
    {"nome": "", "preco": 10.0},
    {"nome": "Fone Bluetooth", "preco": -1.50},
    {"nome": "Fone Bluetooth", "preco": 0.0},
    {"preco": 50.0},
])
def test_validacao_payload_invalido(client, payload_invalido):
    response = client.post("/produtos", json=payload_invalido)
    assert response.status_code == 422

def test_validar_isolamento_de_dados_por_rollback(client):
    response = client.get("/produtos")
    assert response.status_code == 200
    assert response.json() == []