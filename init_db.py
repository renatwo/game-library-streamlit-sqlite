"""
init_db.py

Cria ou atualiza o banco games.db.
"""

import sqlite3

DB_PATH = "games.db"

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS jogos (
    jogo_id     INTEGER PRIMARY KEY,
    nome        TEXT NOT NULL,
    slug        TEXT,
    plataforma  TEXT NOT NULL,
    genero      TEXT NOT NULL,
    quantidade  INTEGER NOT NULL DEFAULT 0,
    cover_url   TEXT
);
"""

DADOS_TESTE = [
    (1, "The Witcher 3: Wild Hunt", "witcher-3", "PC", "RPG", 5, ""),
    (2, "Hogwarts Legacy", "hogwarts-legacy", "PC", "RPG / Aventura", 3, ""),
    (3, "Elden Ring", "elden-ring", "PC", "RPG / Soulslike", 4, ""),
    (4, "God of War Ragnarök", "god-of-war-ragnarok", "PS5", "Ação / Aventura", 2, ""),
    (5, "Cyberpunk 2077", "cyberpunk-2077", "PC", "RPG", 6, ""),
    (6, "Marvel's Spider-Man 2", "marvel-spider-man-2", "PS5", "Ação / Aventura", 3, ""),
    (7, "The Legend of Zelda: Tears of the Kingdom", "zelda-totk", "Nintendo Switch", "Aventura", 2, ""),
    (8, "Mario Kart 8 Deluxe", "mario-kart-8-deluxe", "Nintendo Switch", "Corrida", 5, ""),
]


def ensure_columns(conn):
    cols = {row[1] for row in conn.execute("PRAGMA table_info(jogos)").fetchall()}
    if "slug" not in cols:
        conn.execute("ALTER TABLE jogos ADD COLUMN slug TEXT")
    if "cover_url" not in cols:
        conn.execute("ALTER TABLE jogos ADD COLUMN cover_url TEXT")


def backfill_defaults(conn):
    slug_map = {
        1: "witcher-3",
        2: "hogwarts-legacy",
        3: "elden-ring",
        4: "god-of-war-ragnarok",
        5: "cyberpunk-2077",
        6: "marvel-spider-man-2",
        7: "zelda-totk",
        8: "mario-kart-8-deluxe",
    }
    for jogo_id, slug in slug_map.items():
        conn.execute(
            "UPDATE jogos SET slug = COALESCE(NULLIF(slug, ''), ?) WHERE jogo_id = ?",
            (slug, jogo_id),
        )
    conn.execute("UPDATE jogos SET cover_url = COALESCE(cover_url, '')")


def init_db():
    conn = sqlite3.connect(DB_PATH)
    try:
        conn.execute(CREATE_TABLE_SQL)
        ensure_columns(conn)
        conn.executemany(
            """
            INSERT OR IGNORE INTO jogos
            (jogo_id, nome, slug, plataforma, genero, quantidade, cover_url)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            DADOS_TESTE,
        )
        backfill_defaults(conn)
        conn.commit()
        print(f"Banco '{DB_PATH}' inicializado/atualizado com {len(DADOS_TESTE)} jogos.")
    finally:
        conn.close()


if __name__ == "__main__":
    init_db()
