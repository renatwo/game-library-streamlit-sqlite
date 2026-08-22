"""
database.py

Camada de acesso aos dados da Biblioteca de Games.
"""

import sqlite3
from contextlib import contextmanager

DB_PATH = "games.db"


@contextmanager
def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def listar_jogos() -> list:
    try:
        with get_connection() as conn:
            rows = conn.execute(
                """
                SELECT jogo_id, nome, slug, plataforma, genero, quantidade,
                       COALESCE(cover_url, '') AS cover_url
                FROM jogos
                ORDER BY nome
                """
            ).fetchall()
            return [dict(row) for row in rows]
    except sqlite3.OperationalError:
        return []


def consultar_jogo(jogo_id: int) -> str:
    try:
        with get_connection() as conn:
            row = conn.execute(
                """
                SELECT jogo_id, nome, plataforma, genero, quantidade
                FROM jogos
                WHERE jogo_id = ?
                """,
                (jogo_id,),
            ).fetchone()

            if row is None:
                return f"Jogo {jogo_id} não encontrado na biblioteca."

            return (
                f"🎮 {row['nome']} | "
                f"Plataforma: {row['plataforma']} | "
                f"Gênero: {row['genero']} | "
                f"Disponíveis: {row['quantidade']} unidade(s)."
            )
    except sqlite3.OperationalError:
        return "Não foi possível consultar a biblioteca no momento."
    except Exception as exc:
        return f"Erro inesperado ao consultar o jogo: {exc}"


def pesquisar_jogo(nome: str) -> list:
    if not nome or not nome.strip():
        return []

    try:
        with get_connection() as conn:
            rows = conn.execute(
                """
                SELECT jogo_id, nome, slug, plataforma, genero, quantidade,
                       COALESCE(cover_url, '') AS cover_url
                FROM jogos
                WHERE LOWER(nome) LIKE LOWER(?)
                ORDER BY nome
                """,
                (f"%{nome.strip()}%",),
            ).fetchall()
            return [dict(row) for row in rows]
    except sqlite3.OperationalError:
        return []


def alugar_jogo(jogo_id: int, quantidade: int = 1) -> str:
    if quantidade <= 0:
        return "A quantidade a alugar deve ser maior que zero."

    try:
        with get_connection() as conn:
            row = conn.execute(
                """
                SELECT nome, plataforma, quantidade
                FROM jogos
                WHERE jogo_id = ?
                """,
                (jogo_id,),
            ).fetchone()

            if row is None:
                return f"Jogo {jogo_id} não encontrado na biblioteca."

            if row["quantidade"] < quantidade:
                return (
                    f"❌ Quantidade indisponível para '{row['nome']}'. "
                    f"Disponível: {row['quantidade']}, solicitado: {quantidade}."
                )

            conn.execute(
                """
                UPDATE jogos
                SET quantidade = quantidade - ?
                WHERE jogo_id = ?
                """,
                (quantidade, jogo_id),
            )

            return (
                f"✅ Aluguel confirmado: {quantidade} unidade(s) de "
                f"'{row['nome']}' para {row['plataforma']}."
            )

    except sqlite3.OperationalError:
        return "Não foi possível processar o aluguel no momento."
    except Exception as exc:
        return f"Erro inesperado ao alugar o jogo: {exc}"
