# Nova funcionalidade (PR de teste): relatório de usuários
# Versão CORRIGIDA: query parametrizada e subprocess sem shell, com lista fixa de formatos
import sqlite3
import subprocess

from flask import Flask, abort, request

app = Flask(__name__)

FORMATOS_PERMITIDOS = {"csv", "pdf", "xlsx"}


@app.route("/relatorio")
def relatorio():
    setor = request.args.get("setor", "")
    conn = sqlite3.connect("app.db")
    linhas = conn.execute("SELECT nome FROM usuarios WHERE setor = ?", (setor,)).fetchall()
    return {"usuarios": [l[0] for l in linhas]}


@app.route("/exportar")
def exportar():
    formato = request.args.get("formato", "")
    if formato not in FORMATOS_PERMITIDOS:
        abort(400)
    return subprocess.check_output(["gerar-relatorio", "--formato", formato])
