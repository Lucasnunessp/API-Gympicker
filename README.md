# API de Exercícios

API em Python que recomenda os melhores exercícios para cada grupo muscular. Você informa o grupo que quer treinar e ela devolve os exercícios ordenados pela nota de eficácia do melhor para o pior.

Projeto feito para praticar Python, criação de APIs e banco de dados.

## Tecnologias

- Python
- FastAPI
- SQLite
- Uvicorn

## Como rodar

1. Clone o repositório e entre na pasta do projeto.
2. Instale as dependências:

   python -m pip install fastapi uvicorn

3. Rode a API:

   python -m uvicorn main:app --reload

4. Abra no navegador: http://127.0.0.1:8000/docs

## Rotas

- GET / : mensagem de teste
- GET /exercicios/{grupo} : lista os exercícios do grupo, do melhor para o pior
- POST /exercicios : cadastra um exercício novo (nome, grupo e nota)

Grupos disponíveis: peito, costas, pernas, ombros, biceps e triceps.

## Exemplo

Buscando http://127.0.0.1:8000/exercicios/peito, a API responde:

- Supino reto, nota 10
- Supino inclinado, nota 9
- Crucifixo, nota 7

## Estrutura

- main.py : rotas da API
- database.py : conexão e consultas ao banco SQLite
- exercicios.db : banco de dados, criado automaticamente na primeira execução

## Próximos passos

- Adicionar mais exercícios e grupos musculares
- Rotas para editar e apagar exercícios
- Publicar a API online

## Autor

Lucas, estudante de Ciência da Computação na UNICAP.

GitHub: https://github.com/Lucasnunessp
