"""
Dashboard premium da Biblioteca de Games.
"""

from pathlib import Path

import streamlit as st
from PIL import Image, ImageOps

from database import (
    listar_jogos,
    consultar_jogo,
    pesquisar_jogo,
    alugar_jogo,
)
from init_db import init_db


# ============================================================
# CONFIGURAÇÕES
# ============================================================

BASE_DIR = Path(__file__).parent
ASSETS_DIR = BASE_DIR / "assets"
COVERS_DIR = ASSETS_DIR / "covers"
PLACEHOLDER = ASSETS_DIR / "cover_placeholder.png"

# Todas as capas serão exibidas na proporção 2:3
COVER_WIDTH = 500
COVER_HEIGHT = 750


st.set_page_config(
    page_title="Biblioteca de Games Premium",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="expanded",
)

init_db()


# ============================================================
# FUNÇÕES DE IMAGEM
# ============================================================

def get_cover_path(slug: str, cover_url: str = ""):
    """Procura a capa local pelo slug do jogo."""
    for ext in ["png", "jpg", "jpeg", "webp"]:
        candidate = COVERS_DIR / f"{slug}.{ext}"
        if candidate.exists():
            return str(candidate)

    if cover_url and cover_url.strip():
        return cover_url.strip()

    return str(PLACEHOLDER)


def carregar_capa_padronizada(caminho):
    """
    Padroniza a imagem para 500x750 sem deformar.
    O excedente é cortado centralmente.
    """
    try:
        imagem = Image.open(caminho).convert("RGB")
    except Exception:
        imagem = Image.open(PLACEHOLDER).convert("RGB")

    return ImageOps.fit(
        imagem,
        (COVER_WIDTH, COVER_HEIGHT),
        method=Image.Resampling.LANCZOS,
        centering=(0.5, 0.5),
    )


def mostrar_capa(jogo):
    """Mostra a capa do jogo sempre no mesmo formato visual."""
    caminho = get_cover_path(
        jogo["slug"],
        jogo.get("cover_url", ""),
    )

    if caminho.startswith("http://") or caminho.startswith("https://"):
        st.image(caminho, use_container_width=True)
    else:
        capa = carregar_capa_padronizada(caminho)
        st.image(capa, use_container_width=True)


# ============================================================
# VISUAL / CSS
# ============================================================

st.markdown(
    """
    <style>
    .block-container {
        padding-top: 1rem;
        padding-bottom: 2rem;
        max-width: 1320px;
    }

    .hero {
        border: 1px solid rgba(124, 77, 255, 0.40);
        border-radius: 24px;
        padding: 1.7rem 1.9rem;
        background:
            linear-gradient(
                135deg,
                rgba(12, 17, 27, 0.98),
                rgba(26, 23, 54, 0.98)
            );
        box-shadow: 0 0 30px rgba(124, 77, 255, 0.18);
        margin-bottom: 1.2rem;
    }

    .hero h1 {
        font-size: 2.5rem;
        margin: 0;
        color: white;
    }

    .hero p {
        color: #d0d7de;
        margin-top: 0.5rem;
        font-size: 1rem;
    }

    .chip {
        display: inline-block;
        padding: 0.20rem 0.60rem;
        border-radius: 999px;
        background: rgba(124, 77, 255, 0.22);
        border: 1px solid rgba(124, 77, 255, 0.45);
        color: #ffffff;
        font-size: 0.82rem;
        margin-right: 0.35rem;
        margin-bottom: 0.35rem;
    }

    div[data-testid="metric-container"] {
        background: linear-gradient(135deg, #161B22, #111827);
        border: 1px solid rgba(124, 77, 255, 0.28);
        padding: 12px 16px;
        border-radius: 16px;
    }

    div.stButton > button {
        border-radius: 12px;
        font-weight: 600;
    }

    div[data-testid="stDataFrame"] {
        border-radius: 14px;
        overflow: hidden;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# MENU
# ============================================================

st.sidebar.title("🎮 Menu Gamer")

opcao = st.sidebar.radio(
    "Escolha uma opção:",
    [
        "🏠 Início",
        "🔍 Consultar",
        "🖼️ Catálogo",
        "🎮 Alugar",
        "ℹ️ Sobre",
    ],
)


# ============================================================
# DADOS
# ============================================================

jogos = listar_jogos()


# ============================================================
# CABEÇALHO
# ============================================================

st.markdown(
    """
    <div class="hero">
        <h1>🎮 Biblioteca de Games</h1>
        <p>
            Encontre sua próxima aventura.
            Consulte jogos disponíveis, explore o catálogo
            e realize seu aluguel.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# INÍCIO
# ============================================================

if opcao == "🏠 Início":

    total_titulos = len(jogos)
    total_unidades = sum(jogo["quantidade"] for jogo in jogos)
    total_plataformas = (
        len(set(jogo["plataforma"] for jogo in jogos))
        if jogos else 0
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("🎮 Jogos", total_titulos)
    col2.metric("📦 Disponíveis", total_unidades)
    col3.metric("🕹️ Plataformas", total_plataformas)

    st.markdown("---")
    st.markdown("## ⭐ Jogos em destaque")

    destaques = jogos[:4]
    cols = st.columns(4)

    for col, jogo in zip(cols, destaques):
        with col:
            mostrar_capa(jogo)
            st.markdown(f"### {jogo['nome']}")
            st.caption(f"{jogo['plataforma']} • {jogo['genero']}")
            st.markdown(
                f"📦 **{jogo['quantidade']} disponível(is)**"
            )

    st.markdown("---")
    st.markdown("## 📚 Biblioteca")

    if jogos:
        tabela = []

        for jogo in jogos:
            tabela.append(
                {
                    "Jogo": jogo["nome"],
                    "Plataforma": jogo["plataforma"],
                    "Gênero": jogo["genero"],
                    "Disponíveis": jogo["quantidade"],
                }
            )

        st.dataframe(
            tabela,
            use_container_width=True,
            hide_index=True,
        )
    else:
        st.warning("Nenhum jogo cadastrado.")


# ============================================================
# CONSULTAR
# ============================================================

elif opcao == "🔍 Consultar":

    st.markdown("## 🔍 Buscar jogo")

    modo = st.radio(
        "Pesquisar por:",
        ["Nome", "ID"],
        horizontal=True,
    )

    if modo == "Nome":

        termo = st.text_input(
            "Digite o nome do jogo:",
            placeholder="Ex.: Elden Ring",
        )

        if st.button("🔎 Pesquisar", use_container_width=True):

            resultados = pesquisar_jogo(termo)

            if not resultados:
                st.warning("Nenhum jogo encontrado.")
            else:
                for jogo in resultados:

                    left, right = st.columns([1, 1.45])

                    with left:
                        mostrar_capa(jogo)

                    with right:
                        st.markdown(f"## {jogo['nome']}")

                        st.markdown(
                            f"""
                            <span class="chip">{jogo['plataforma']}</span>
                            <span class="chip">{jogo['genero']}</span>
                            """,
                            unsafe_allow_html=True,
                        )

                        st.markdown(
                            f"""
                            ### 📦 Disponibilidade

                            **{jogo['quantidade']} unidade(s)**
                            """
                        )

                        st.caption(
                            f"ID do jogo: {jogo['jogo_id']}"
                        )

                    st.divider()

    else:

        jogo_id = st.number_input(
            "ID do jogo:",
            min_value=1,
            step=1,
            value=1,
        )

        if st.button("🔎 Consultar", use_container_width=True):

            mensagem = consultar_jogo(int(jogo_id))

            jogo = next(
                (
                    j
                    for j in jogos
                    if j["jogo_id"] == int(jogo_id)
                ),
                None,
            )

            if "não encontrado" in mensagem.lower():
                st.error(mensagem)
            else:
                if jogo:
                    left, right = st.columns([1, 1.45])

                    with left:
                        mostrar_capa(jogo)

                    with right:
                        st.markdown(f"## {jogo['nome']}")

                        st.markdown(
                            f"""
                            <span class="chip">{jogo['plataforma']}</span>
                            <span class="chip">{jogo['genero']}</span>
                            """,
                            unsafe_allow_html=True,
                        )

                        st.success(
                            f"📦 {jogo['quantidade']} unidade(s) disponível(is)."
                        )


# ============================================================
# CATÁLOGO
# ============================================================

elif opcao == "🖼️ Catálogo":

    st.markdown("## 🖼️ Catálogo de Games")

    plataformas = (
        ["Todas"]
        + sorted({jogo["plataforma"] for jogo in jogos})
    )

    generos = (
        ["Todos"]
        + sorted({jogo["genero"] for jogo in jogos})
    )

    filtro1, filtro2 = st.columns(2)

    plataforma = filtro1.selectbox(
        "🎮 Plataforma",
        plataformas,
    )

    genero = filtro2.selectbox(
        "🏷️ Gênero",
        generos,
    )

    filtrados = []

    for jogo in jogos:

        if (
            plataforma != "Todas"
            and jogo["plataforma"] != plataforma
        ):
            continue

        if (
            genero != "Todos"
            and jogo["genero"] != genero
        ):
            continue

        filtrados.append(jogo)

    if not filtrados:
        st.warning(
            "Nenhum jogo encontrado para esse filtro."
        )
    else:

        for i in range(0, len(filtrados), 4):

            row = filtrados[i:i + 4]
            cols = st.columns(4)

            for col, jogo in zip(cols, row):

                with col:
                    mostrar_capa(jogo)

                    st.markdown(
                        f"### {jogo['nome']}"
                    )

                    st.caption(
                        f"{jogo['plataforma']} • {jogo['genero']}"
                    )

                    st.markdown(
                        f"📦 **{jogo['quantidade']} disponível(is)**"
                    )


# ============================================================
# ALUGAR
# ============================================================

elif opcao == "🎮 Alugar":

    st.markdown("## 🎮 Alugar um Game")

    if not jogos:
        st.warning("Nenhum jogo disponível.")

    else:
        mapa = {
            (
                f"{jogo['jogo_id']} - "
                f"{jogo['nome']} "
                f"({jogo['plataforma']})"
            ): jogo
            for jogo in jogos
        }

        escolha = st.selectbox(
            "Escolha o jogo:",
            list(mapa.keys()),
        )

        jogo = mapa[escolha]

        left, right = st.columns([1, 1.35])

        with left:
            mostrar_capa(jogo)

        with right:

            st.markdown(
                f"# {jogo['nome']}"
            )

            st.markdown(
                f"""
                <span class="chip">{jogo['plataforma']}</span>
                <span class="chip">{jogo['genero']}</span>
                """,
                unsafe_allow_html=True,
            )

            st.markdown("---")

            st.markdown(
                f"""
                ### 📦 Disponibilidade

                **{jogo['quantidade']} unidade(s)**
                """
            )

            quantidade = st.number_input(
                "Quantidade para alugar:",
                min_value=1,
                step=1,
                value=1,
            )

            if st.button(
                "🎮 Confirmar aluguel",
                use_container_width=True,
                type="primary",
            ):

                resultado = alugar_jogo(
                    jogo["jogo_id"],
                    int(quantidade),
                )

                if resultado.startswith("✅"):
                    st.success(resultado)
                    st.balloons()
                else:
                    st.error(resultado)


# ============================================================
# SOBRE
# ============================================================

elif opcao == "ℹ️ Sobre":

    st.markdown("## ℹ️ Sobre o Projeto")

    st.markdown(
        """
### 🎮 Biblioteca de Games

Projeto desenvolvido em Python para simular uma
biblioteca/locadora de jogos.

### 🛠️ Tecnologias utilizadas

- 🐍 Python
- 🎨 Streamlit
- 💾 SQLite
- 🌐 Flask
- 🚀 Render

### 🖼️ Sistema de capas

As capas ficam dentro da pasta `assets/covers/`.

Todas as imagens são automaticamente padronizadas
para a proporção **2:3**.

Isso significa que capas com tamanhos diferentes
serão exibidas visualmente no mesmo formato.

### ⚙️ Funcionalidades

- consultar jogos;
- pesquisar por nome;
- pesquisar por ID;
- filtrar por plataforma;
- filtrar por gênero;
- visualizar catálogo;
- consultar disponibilidade;
- realizar aluguel;
- controlar automaticamente as unidades disponíveis.
        """
    )


# ============================================================
# RODAPÉ
# ============================================================

st.markdown("---")

st.caption(
    "🎮 Biblioteca de Games | Python + Streamlit + SQLite + Render"
)