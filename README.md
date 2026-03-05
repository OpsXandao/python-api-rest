# API REST de Produtos (FastAPI)

API simples para cadastro de produtos em memoria usando FastAPI.

## Requisitos

- Python 3.10+
- `pip`

## Instalacao

```bash
python -m venv .venv
source .venv/bin/activate
pip install fastapi uvicorn
```

## Como executar

```bash
uvicorn main:app --reload
```

Servidor local:

- API: `http://127.0.0.1:8000`
- Swagger UI: `http://127.0.0.1:8000/docs`
- Redoc: `http://127.0.0.1:8000/redoc`

## Endpoints

### `GET /`
Retorna status da API.

Exemplo de resposta:

```json
{"mensagem": "Api online"}
```

### `POST /products`
Cria um produto.

Body:

```json
{
  "id": 1,
  "name": "Teclado",
  "price": 199.9
}
```

### `GET /products`
Lista todos os produtos cadastrados.

### `GET /products/{id_product}`
Busca um produto por ID.

### `PUT /products/{id_product}`
Atualiza nome e preco de um produto.

Body:

```json
{
  "name": "Teclado Mecanico",
  "price": 249.9
}
```

### `DELETE /products/{id_product}`
Remove um produto por ID.

## Testes rapidos com curl

```bash
# Criar produto
curl -X POST http://127.0.0.1:8000/products \
  -H "Content-Type: application/json" \
  -d '{"id":1,"name":"Mouse","price":99.9}'

# Listar produtos
curl http://127.0.0.1:8000/products

# Buscar produto por ID
curl http://127.0.0.1:8000/products/1

# Atualizar produto
curl -X PUT http://127.0.0.1:8000/products/1 \
  -H "Content-Type: application/json" \
  -d '{"name":"Mouse Gamer","price":129.9}'

# Deletar produto
curl -X DELETE http://127.0.0.1:8000/products/1
```

## Observacoes

- O armazenamento e em memoria (lista Python).
- Ao reiniciar a API, os dados sao perdidos.
- Historico de evolucao do desenvolvimento: `EVOLUCAO.md`.
