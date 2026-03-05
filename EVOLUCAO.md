# Evolucao do Desenvolvimento da API REST

Data: 2026-03-04

## Resumo

Este documento registra a evolucao da API REST em Python (FastAPI), incluindo erros encontrados, correcoes aplicadas e estimativa de tempo.

## Linha do tempo

1. 19:38 - Inicio da sessao no diretorio do projeto.
2. 19:47 - Projeto reiniciado para modo ensino (pasta limpa).
3. 19:48 - Ambiente virtual criado (`.venv`) e execucao inicial com `uvicorn`.
4. Entre 19:48 e 20:44 - Implementacao guiada de endpoints e depuracao:
   - ajuste de `raise.HTTPException` para `raise HTTPException`
   - import de `HTTPException`
   - correcao de rota `@app.get("products")` para `@app.get("/products")`
   - correcao de indentacao do `raise` fora do `for`
   - padronizacao de nomes de funcao e resposta
5. 20:44 - `main.py` final ajustado e pronto para subir com `uvicorn`.

## Evolucao tecnica

- Etapa 1: estrutura minima com `FastAPI` e endpoint raiz.
- Etapa 2: adicao de `POST /products` e armazenamento em memoria.
- Etapa 3: adicao de `GET /products` (listagem).
- Etapa 4: adicao de `GET /products/{id_product}` com retorno 404 quando nao encontrado.
- Etapa 5: adicao de `DELETE /products/{id_product}` com retorno 404 quando nao encontrado.
- Etapa 6: depuracao de sintaxe e semantica de excecoes/rotas.

## Tempo que voce levou

Estimativa baseada nos horarios observados no terminal desta sessao:

- Tempo total da sessao: **~1h06min** (19:38 -> 20:44).
- Tempo no modo "ensinar e voce codar": **~57min** (19:47 -> 20:44).

Observacao: os valores sao aproximados porque refletem os marcos visiveis no terminal, nao um cronometro continuo.
