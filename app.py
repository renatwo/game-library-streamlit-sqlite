"""
app.py

API Flask da Biblioteca de Games.

Endpoints:
- GET /
- GET /jogos
- GET /consultar_jogo/<jogo_id>
- GET /pesquisar_jogo?nome=...
- POST /alugar_jogo
"""

import os
from flask import Flask, jsonify, request

from database import listar_jogos, consultar_jogo, pesquisar_jogo, alugar_jogo
from init_db import init_db


SYSTEM_INSTRUCTIONS = """
Você é o "Agente da Biblioteca de Games".

Sua função é auxiliar usuários a consultar jogos disponíveis e realizar alugueis.

Regras:
- Sempre consulte os dados antes de informar disponibilidade.
- Nunca invente quantidades.
- Não permita aluguel sem quantidade suficiente.
- Caso o jogo não exista, informe isso de forma clara.
- Seja direto, simpático e utilize linguagem relacionada ao universo gamer.
"""


AGENT_CONFIG = {
    "nome": "Agente da Biblioteca de Games",
    "modelo": "gpt-4o-mini",
    "instrucoes": SYSTEM_INSTRUCTIONS.strip(),
    "temperatura": 0.2,
    "max_tokens": 500,
}


class Agente:
    """Representação simples de um agente com ferramentas registradas."""

    def __init__(self, nome, modelo, instrucoes, temperatura=0.2, max_tokens=500):
        self.nome = nome
        self.modelo = modelo
        self.instrucoes = instrucoes
        self.temperatura = temperatura
        self.max_tokens = max_tokens
        self.ferramentas = {}

    def registrar_ferramenta(self, func):
        self.ferramentas[func.__name__] = func

    def executar_ferramenta(self, nome_ferramenta, **kwargs):
        if nome_ferramenta not in self.ferramentas:
            return f"Ferramenta '{nome_ferramenta}' não registrada."
        return self.ferramentas[nome_ferramenta](**kwargs)


agente_games = Agente(**AGENT_CONFIG)
agente_games.registrar_ferramenta(listar_jogos)
agente_games.registrar_ferramenta(consultar_jogo)
agente_games.registrar_ferramenta(pesquisar_jogo)
agente_games.registrar_ferramenta(alugar_jogo)


app = Flask(__name__)
init_db()


@app.route("/", methods=["GET"])
def health_check():
    return jsonify({"status": "ok", "agente": agente_games.nome})


@app.route("/jogos", methods=["GET"])
def rota_listar_jogos():
    return jsonify({"jogos": listar_jogos()})


@app.route("/consultar_jogo/<int:jogo_id>", methods=["GET"])
def rota_consultar_jogo(jogo_id):
    return jsonify({"resultado": consultar_jogo(jogo_id)})


@app.route("/pesquisar_jogo", methods=["GET"])
def rota_pesquisar_jogo():
    nome = request.args.get("nome", "")
    return jsonify({"jogos": pesquisar_jogo(nome)})


@app.route("/alugar_jogo", methods=["POST"])
def rota_alugar_jogo():
    try:
        payload = request.get_json(force=True, silent=True) or {}
        jogo_id = payload.get("jogo_id")
        quantidade = payload.get("quantidade", 1)

        if jogo_id is None:
            return jsonify({"erro": "Campo 'jogo_id' é obrigatório."}), 400

        resultado = alugar_jogo(int(jogo_id), int(quantidade))
        return jsonify({"resultado": resultado})

    except (TypeError, ValueError):
        return jsonify({"erro": "jogo_id e quantidade devem ser números inteiros."}), 400
    except Exception as exc:
        return jsonify({"erro": str(exc)}), 500


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
