from fastapi import FastAPI
from pydantic import BaseModel

import database

app = FastAPI(title="API de Exercícios")

# Exercícios que entram no banco na primeira vez que a API roda
EXERCICIOS_INICIAIS = [
    ("Supino reto", "peito", 10),
    ("Supino inclinado", "peito", 9),
    ("Crucifixo", "peito", 7),
    ("Barra fixa", "costas", 10),
    ("Remada curvada", "costas", 9),
    ("Puxada na frente", "costas", 8),
    ("Agachamento livre", "pernas", 10),
    ("Leg press", "pernas", 8),
    ("Cadeira extensora", "pernas", 6),
    ("Desenvolvimento com halteres", "ombros", 10),
    ("Elevação lateral", "ombros", 8),
    ("Rosca direta", "biceps", 9),
    ("Rosca martelo", "biceps", 8),
    ("Tríceps testa", "triceps", 9),
    ("Tríceps corda", "triceps", 8),
]


# Modelo do exercício novo. O FastAPI usa isso pra conferir os dados que chegam.
class ExercicioNovo(BaseModel):
    nome: str
    grupo: str
    nota: int


# Roda uma vez, quando a API liga: cria a tabela e preenche se estiver vazia
@app.on_event("startup")
def iniciar():
    database.criar_tabela()
    if not database.buscar_por_grupo("peito"):
        for nome, grupo, nota in EXERCICIOS_INICIAIS:
            database.adicionar_exercicio(nome, grupo, nota)


@app.get("/")
def inicio():
    return {"mensagem": "API de exercícios funcionando"}


# Busca por grupo muscular. Exemplo: /exercicios/peito
@app.get("/exercicios/{grupo}")
def buscar_por_grupo(grupo: str):
    encontrados = database.buscar_por_grupo(grupo)
    if not encontrados:
        return {"erro": f"Nenhum exercício encontrado para '{grupo}'"}
    return encontrados


# Cadastra um exercício novo. Dá pra testar na página /docs.
@app.post("/exercicios")
def cadastrar(exercicio: ExercicioNovo):
    database.adicionar_exercicio(exercicio.nome, exercicio.grupo, exercicio.nota)
    return {"mensagem": "Exercício cadastrado", "exercicio": exercicio}

# Apaga um exercício pelo nome e grupo. Dá pra testar na página /docs.
@app.delete("/exercicios")
def apagar(nome: str, grupo: str):
    apagados = database.apagar_exercicio(nome, grupo)
    if apagados == 0:
        return {"erro": "Nenhum exercício encontrado com esse nome e grupo"}
    return {"mensagem": f"{apagados} exercício(s) apagado(s)"}
