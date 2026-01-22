from fastapi import FastAPI
import psycopg2
import os

app = FastAPI()

DATABASE_URL = os.getenv("DATABASE_URL")

@app.get("/")
def read_root():
    return {"status": "A biblioteca está online!"}

@app.get("/livros")
def get_livros():
    conn = psycopg2.connect(DATABASE_URL)
    cur = conn.cursor()
    cur.execute("SELECT id, titulo, autor FROM livros;")
    livros = cur.fetchall()
    cur.close()
    conn.close()
    return {"livros": livros}