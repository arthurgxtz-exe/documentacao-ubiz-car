"""API local para demonstrar o fluxo de uma solicitação de corrida."""

import argparse
import json
import re
import sqlite3
from contextlib import closing
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

DATABASE = Path("corridas-demo.sqlite3")
TRANSICOES = {
    "solicitada": {"aceita", "cancelada", "nao_atendida"},
    "aceita": {"em_andamento", "cancelada"},
    "em_andamento": {"finalizada"},
}
SCHEMA = """
CREATE TABLE IF NOT EXISTS corridas (
    id INTEGER PRIMARY KEY,
    origem TEXT NOT NULL,
    destino TEXT NOT NULL,
    distancia_m INTEGER NOT NULL CHECK (distancia_m BETWEEN 1 AND 100000),
    estimativa_centavos INTEGER NOT NULL,
    estado TEXT NOT NULL DEFAULT 'solicitada' CHECK (estado IN (
        'solicitada', 'aceita', 'em_andamento', 'finalizada',
        'cancelada', 'nao_atendida'
    )),
    criada_em TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
)
"""


def dados_da_corrida(body):
    origem = body.get("origem")
    destino = body.get("destino")
    distancia = body.get("distancia_m")
    if not isinstance(origem, str) or not isinstance(destino, str):
        raise ValueError("Origem e destino precisam ser textos.")
    origem, destino = origem.strip(), destino.strip()
    if not origem or not destino or origem.casefold() == destino.casefold():
        raise ValueError("Informe uma origem e um destino diferentes.")
    if type(distancia) is not int or not 1 <= distancia <= 100000:
        raise ValueError("Informe uma distância de 1 a 100000 metros.")
    # Tarifa fictícia de R$ 5,00 mais R$ 2,00 por quilômetro.
    centavos = 500 + (distancia * 200 + 500) // 1000
    return origem, destino, distancia, centavos


class API(BaseHTTPRequestHandler):
    def responder(self, status, dados):
        payload = json.dumps(dados, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def ler_json(self):
        tamanho = int(self.headers.get("Content-Length", "0"))
        if not 1 <= tamanho <= 8192:
            raise ValueError("Envie um corpo JSON de até 8192 bytes.")
        dados = json.loads(self.rfile.read(tamanho))
        if not isinstance(dados, dict):
            raise ValueError("Envie um objeto JSON.")
        return dados

    def do_GET(self):
        if self.path != "/corridas":
            return self.responder(404, {"erro": "Rota inexistente."})
        with closing(sqlite3.connect(DATABASE)) as db:
            db.row_factory = sqlite3.Row
            corridas = db.execute("SELECT * FROM corridas ORDER BY id DESC")
            self.responder(200, [dict(corrida) for corrida in corridas])

    def do_POST(self):
        if self.path not in {"/estimativas", "/corridas"}:
            return self.responder(404, {"erro": "Rota inexistente."})
        try:
            origem, destino, distancia, centavos = dados_da_corrida(self.ler_json())
        except ValueError as erro:
            return self.responder(400, {"erro": str(erro)})

        if self.path == "/estimativas":
            return self.responder(200, {"estimativa_centavos": centavos})

        with closing(sqlite3.connect(DATABASE)) as db, db:
            cursor = db.execute(
                "INSERT INTO corridas (origem, destino, distancia_m, estimativa_centavos) "
                "VALUES (?, ?, ?, ?)",
                (origem, destino, distancia, centavos),
            )
            corrida_id = cursor.lastrowid
        self.responder(201, {
            "id": corrida_id, "estado": "solicitada", "estimativa_centavos": centavos
        })

    def do_PATCH(self):
        caminho = re.fullmatch(r"/corridas/([1-9][0-9]{0,17})", self.path)
        if not caminho:
            return self.responder(404, {"erro": "Rota inexistente."})
        try:
            novo_estado = self.ler_json().get("estado")
            if not isinstance(novo_estado, str):
                raise ValueError("Informe o estado como texto.")
        except ValueError as erro:
            return self.responder(400, {"erro": str(erro)})

        corrida_id = int(caminho[1])
        with closing(sqlite3.connect(DATABASE)) as db, db:
            corrida = db.execute(
                "SELECT estado FROM corridas WHERE id = ?", (corrida_id,)
            ).fetchone()
            if corrida is None:
                return self.responder(404, {"erro": "Corrida não encontrada."})
            estado_atual = corrida[0]
            if novo_estado not in TRANSICOES.get(estado_atual, set()):
                return self.responder(409, {"erro": "Transição de estado inválida."})
            resultado = db.execute(
                "UPDATE corridas SET estado = ? WHERE id = ? AND estado = ?",
                (novo_estado, corrida_id, estado_atual),
            )
            if resultado.rowcount != 1:
                return self.responder(409, {"erro": "A corrida já foi atualizada."})
        self.responder(200, {"id": corrida_id, "estado": novo_estado})


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--db", type=Path, default=DATABASE)
    cli.add_argument("--port", type=int, default=8000)
    opcoes = cli.parse_args()
    DATABASE = opcoes.db
    with closing(sqlite3.connect(DATABASE)) as conexao, conexao:
        conexao.execute(SCHEMA)
    with HTTPServer(("127.0.0.1", opcoes.port), API) as servidor:
        print(f"Demonstração disponível em http://127.0.0.1:{servidor.server_port}", flush=True)
        try:
            servidor.serve_forever()
        except KeyboardInterrupt:
            pass
