from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# CONEXÃO COM BANCO
def conectar():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

# CRIAR TABELA
def criar_tabela():

    conn = conectar()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()

criar_tabela()

# PAGINA INICIAL
@app.route("/", methods=["GET", "POST"])
def home():

    conn = conectar()

    # SALVAR
    if request.method == "POST":

        nome = request.form["nome"]

        conn.execute(
            "INSERT INTO usuarios (nome) VALUES (?)",
            (nome,)
        )

        conn.commit()

        return redirect("/")

    # BUSCAR
    usuarios = conn.execute(
        "SELECT * FROM usuarios"
    ).fetchall()

    conn.close()

    return render_template(
        "index.html",
        usuarios=usuarios
    )

# DELETAR
@app.route("/deletar/<int:id>")
def deletar(id):

    conn = conectar()

    conn.execute(
        "DELETE FROM usuarios WHERE id = ?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")

# RODAR SITE
if __name__ == "__main__":
    app.run(debug=True)