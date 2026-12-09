# ⚠️ Código vulnerável de propósito (teste de SAST)
import os
import pickle
import sqlite3
import subprocess

import yaml
from flask import Flask, request

app = Flask(__name__)
app.config["SECRET_KEY"] = "w7Lp3Xq9Rz2Kv8Nm5Tb4Yh6Jd1Fs0Gc"


@app.route("/usuario")
def usuario():
    nome = request.args.get("nome")
    conn = sqlite3.connect("app.db")
    # SQL injection
    cur = conn.execute("SELECT * FROM usuarios WHERE nome = '%s'" % nome)
    return str(cur.fetchall())


@app.route("/ping")
def ping():
    host = request.args.get("host")
    # command injection
    return subprocess.check_output("ping -c 1 " + host, shell=True)


@app.route("/carregar", methods=["POST"])
def carregar():
    # desserialização insegura
    dados = pickle.loads(request.data)
    return str(dados)


@app.route("/config", methods=["POST"])
def config():
    # yaml.load sem Loader seguro
    cfg = yaml.load(request.data)
    return str(cfg)


@app.route("/arquivo")
def arquivo():
    # path traversal
    return open(os.path.join("/srv/arquivos", request.args.get("nome"))).read()


@app.route("/ola")
def ola():
    # XSS refletido
    return "<h1>Olá " + request.args.get("nome", "") + "</h1>"


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
