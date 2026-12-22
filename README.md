# Sistema Bancário com API

Simulate individual and business accounts with atomic balance changes in cents.

## Run locally

Use Python 3.12 in a virtual environment. Run `pip install -r requirements.txt`, `python check.py` and `flask --app app run`.

Local learning service. See [check.py](check.py) for sample requests. This simulation uses a sample withdrawal limit of 500 BRL for individuals. It has no authentication or real financial integration.

## Project structure

The service package separates accounts rules from the web entry point. Database initialization is isolated in service/database.py.

## Verification

Run `python check.py` using the dependencies in requirements.txt.

<!-- fluxo -->
## Conta e movimentações

Abra uma conta PF, deposite 10.000 centavos e saque 2.500. A consulta final mostra o saldo de 7.500 centavos.

### Regras de negócio

- A conta precisa de nome e tipo `PF` ou `PJ`. Cada movimento exige um inteiro de 1 a 100.000.000 centavos.
- O saldo não pode ficar negativo. O saque de pessoa física tem limite adicional de 50.000 centavos por operação. Uma movimentação recusada por conta, saldo ou limite retorna 422.

### Fluxo HTTP verificado

| Etapa | Ação | Requisição | HTTP |
| ---: | --- | --- | ---: |
| 1 | Abrir conta | `POST /accounts` | 201 |
| 2 | Depositar | `POST /accounts/{id}/deposit` | 200 |
| 3 | Sacar | `POST /accounts/{id}/withdraw` | 200 |
| 4 | Consultar saldo | `GET /accounts/{id}` | 200 |

### Swagger e exemplos

O [contrato OpenAPI](docs/fluxo/openapi.json) reúne as operações do exemplo e as respostas da execução local em `http://127.0.0.1:5000`.

<details>
<summary>Abrir o contrato no Swagger UI local</summary>

Na raiz do repositório, execute o comando abaixo e abra [o Swagger UI](http://127.0.0.1:8091). O contêiner serve a documentação. Inicie a aplicação separadamente para consultar as rotas. As chamadas pelo navegador dependem das permissões de origem da API.

```sh
docker run --rm -p 127.0.0.1:8091:8080 \
  -v "$PWD/docs/fluxo:/exemplos:ro" \
  -e SWAGGER_JSON=/exemplos/openapi.json swaggerapi/swagger-ui
```

</details>

**1. Swagger UI com as operações de conta e movimentações**

![Swagger UI com as operações de conta e movimentações](docs/fluxo/1.png)

**2. Abrir conta no Swagger UI**

![Abrir conta no Swagger UI](docs/fluxo/2.png)
<!-- /fluxo -->
