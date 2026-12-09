# Nova funcionalidade (PR de teste): relatório de usuários
# Vulnerabilidades INTRODUZIDAS por este PR, para testar o gate do Jenkins
import sqlite3
import subprocess

from flask import Flask, request

app = Flask(__name__)


@app.route("/relatorio")
def relatorio():
    setor = request.args.get("setor")
    conn = sqlite3.connect("app.db")
    # SQL injection (nova)
    linhas = conn.execute("SELECT nome FROM usuarios WHERE setor = '" + setor + "'").fetchall()
    return {"usuarios": [l[0] for l in linhas]}


@app.route("/exportar")
def exportar():
    formato = request.args.get("formato")
    # command injection (nova)
    return subprocess.check_output("gerar-relatorio --formato " + formato, shell=True)
