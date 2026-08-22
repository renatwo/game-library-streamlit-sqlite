<div align="center">

# 🎮 Biblioteca de Games Premium

### Uma biblioteca gamer visual, moderna e interativa

Sistema desenvolvido com **Python + Streamlit + SQLite**, criado para consultar jogos, visualizar capas, filtrar por plataforma e gênero e realizar alugueis de forma simples.

<br>

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge\&logo=python\&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=for-the-badge\&logo=streamlit\&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge\&logo=sqlite\&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-API-000000?style=for-the-badge\&logo=flask\&logoColor=white)
![Render](https://img.shields.io/badge/Render-Deploy-46E3B7?style=for-the-badge\&logo=render\&logoColor=000000)
![GitHub](https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge\&logo=github\&logoColor=white)

</div>

---

## 🕹️ Sobre o projeto

A **Biblioteca de Games Premium** é um mini sistema de gerenciamento e aluguel de jogos desenvolvido em Python.

O projeto possui uma interface visual criada com **Streamlit**, armazenamento local utilizando **SQLite** e uma API complementar desenvolvida com **Flask**.

A proposta é simular uma pequena biblioteca ou locadora gamer, permitindo ao usuário navegar pelo catálogo, consultar a disponibilidade dos jogos e realizar alugueis.

---

## ✨ Funcionalidades

🎮 **Catálogo de jogos**
Visualização dos games cadastrados em um catálogo organizado.

🖼️ **Capas personalizadas**
Cada jogo pode utilizar sua própria imagem dentro do projeto.

🔍 **Pesquisa de jogos**
Busca por nome ou ID.

🎯 **Filtros inteligentes**
Filtragem por plataforma e gênero.

📦 **Controle de disponibilidade**
A quantidade disponível de cada jogo é consultada diretamente no banco SQLite.

🛒 **Aluguel de games**
Ao confirmar um aluguel, a quantidade disponível é automaticamente atualizada.

⚠️ **Validação automática**
O sistema impede o aluguel quando não existem unidades suficientes.

📐 **Capas padronizadas**
As imagens são automaticamente ajustadas para a proporção **2:3**, mantendo o catálogo organizado mesmo quando os arquivos possuem dimensões diferentes.

---

## 🖥️ Interface

A aplicação possui um menu lateral com diferentes áreas:

```text
🏠 Início
🔍 Consultar
🖼️ Catálogo
🎮 Alugar
ℹ️ Sobre
```

Na página inicial são exibidos indicadores como:

```text
🎮 Quantidade de jogos
📦 Unidades disponíveis
🕹️ Plataformas cadastradas
```

Além disso, o sistema possui uma seção de **Jogos em Destaque** com as capas dos games.

---

## 🎮 Jogos disponíveis

O banco de demonstração possui inicialmente os seguintes títulos:

| ID | Jogo                                      | Plataforma      | Gênero          |
| -: | ----------------------------------------- | --------------- | --------------- |
|  1 | The Witcher 3: Wild Hunt                  | PC              | RPG             |
|  2 | Hogwarts Legacy                           | PC              | RPG / Aventura  |
|  3 | Elden Ring                                | PC              | RPG / Soulslike |
|  4 | God of War Ragnarök                       | PS5             | Ação / Aventura |
|  5 | Cyberpunk 2077                            | PC              | RPG             |
|  6 | Marvel's Spider-Man 2                     | PS5             | Ação / Aventura |
|  7 | The Legend of Zelda: Tears of the Kingdom | Nintendo Switch | Aventura        |
|  8 | Mario Kart 8 Deluxe                       | Nintendo Switch | Corrida         |

---

## 🛠️ Tecnologias utilizadas

### 🐍 Python

Responsável pela lógica principal do projeto, manipulação dos dados e integração entre as diferentes partes da aplicação.

### 🎨 Streamlit

Utilizado para construir toda a interface visual da biblioteca.

Com ele foram desenvolvidos:

* menu lateral;
* catálogo;
* cards;
* filtros;
* indicadores;
* formulários;
* consulta de jogos;
* tela de aluguel.

### 💾 SQLite

Banco de dados local utilizado para armazenar:

* jogos;
* plataforma;
* gênero;
* quantidade disponível;
* slug da imagem;
* informações do catálogo.

### 🌐 Flask

Utilizado para disponibilizar uma API REST complementar para o sistema.

Endpoints disponíveis:

```text
GET  /
GET  /jogos
GET  /consultar_jogo/<jogo_id>
GET  /pesquisar_jogo?nome=...
POST /alugar_jogo
```

### 🖼️ Pillow

Biblioteca utilizada para trabalhar com as imagens das capas.

As capas são processadas automaticamente para manter a proporção:

```text
500 x 750
```

Isso evita que uma capa fique maior ou menor do que outra na interface.

### 🚀 Render

Responsável pela hospedagem da aplicação na nuvem.

### 🐙 GitHub

Utilizado para versionamento e armazenamento do código-fonte.

---

## 🧰 Stack do projeto

```text
Python
│
├── Streamlit
│   └── Interface visual
│
├── Flask
│   └── API REST
│
├── SQLite
│   └── Banco de dados
│
└── Pillow
    └── Processamento das capas

GitHub
│
└── Versionamento

Render
│
└── Deploy em nuvem
```

---

## 📁 Estrutura do projeto

```text
game-library-streamlit-sqlite/
│
├── .streamlit/
│   └── config.toml
│
├── assets/
│   │
│   ├── banner.png
│   ├── cover_placeholder.png
│   │
│   └── covers/
│       ├── witcher-3.jpg
│       ├── hogwarts-legacy.jpg
│       ├── elden-ring.webp
│       ├── god-of-war-ragnarok.jpg
│       ├── cyberpunk-2077.png
│       ├── marvel-spider-man-2.jpg
│       ├── zelda-totk.png
│       └── mario-kart-8-deluxe.png
│
├── app.py
├── database.py
├── games.db
├── init_db.py
├── streamlit_app.py
├── requirements.txt
├── render.yaml
├── Procfile
├── .env.example
└── README.md
```

---

## 🖼️ Sistema de capas

As imagens dos jogos ficam dentro da pasta:

```text
assets/covers/
```

O sistema identifica automaticamente as imagens utilizando o **slug** cadastrado para cada jogo.

Exemplo:

```text
The Witcher 3
↓
witcher-3.jpg
```

Os nomes utilizados atualmente são:

```text
witcher-3.jpg
hogwarts-legacy.jpg
elden-ring.webp
god-of-war-ragnarok.jpg
cyberpunk-2077.png
marvel-spider-man-2.jpg
zelda-totk.png
mario-kart-8-deluxe.png
```

São aceitos os formatos:

```text
.jpg
.jpeg
.png
.webp
```

Caso uma imagem não seja encontrada, o sistema utiliza automaticamente:

```text
cover_placeholder.png
```

---

## 📐 Padronização automática das capas

Mesmo que as imagens tenham tamanhos diferentes, o sistema utiliza **Pillow + ImageOps** para manter todas visualmente padronizadas.

Proporção utilizada:

```text
2:3
```

Resolução de processamento:

```text
500 x 750 px
```

Isso mantém o catálogo visualmente alinhado.

---

## ⚙️ Como executar localmente

### 1. Clone o projeto

```bash
git clone https://github.com/renatwo/game-library-streamlit-sqlite.git
```

### 2. Entre na pasta

```bash
cd game-library-streamlit-sqlite
```

### 3. Instale as dependências

```bash
python -m pip install -r requirements.txt
```

### 4. Inicialize o banco

```bash
python init_db.py
```

### 5. Execute o Streamlit

```bash
python -m streamlit run streamlit_app.py
```

Depois acesse:

```text
http://localhost:8501
```

---

## 🌐 Executar a API Flask

A API também pode ser executada separadamente:

```bash
python app.py
```

Por padrão:

```text
http://localhost:5000
```

---

## 🚀 Deploy no Render

O projeto está preparado para ser hospedado utilizando o **Render**.

### Build Command

```bash
pip install -r requirements.txt
```

### Start Command

```bash
streamlit run streamlit_app.py --server.port $PORT --server.address 0.0.0.0 --server.headless true
```

O Render instala automaticamente todas as dependências presentes no:

```text
requirements.txt
```

---

## 🗄️ Banco de dados

A aplicação utiliza:

```text
games.db
```

O SQLite possui uma tabela principal:

```text
jogos
```

Com campos como:

```text
jogo_id
nome
slug
plataforma
genero
quantidade
cover_url
```

---

## 🔎 Exemplo de fluxo

```text
Usuário acessa o catálogo
        ↓
Seleciona um jogo
        ↓
Sistema consulta o SQLite
        ↓
Verifica quantidade disponível
        ↓
Usuário confirma o aluguel
        ↓
Sistema atualiza o banco
        ↓
Quantidade disponível é reduzida
```

---

## 🎯 Objetivo do projeto

Este projeto foi desenvolvido com foco em praticar conceitos importantes de desenvolvimento de software:

* Python;
* desenvolvimento de interfaces;
* banco de dados;
* operações CRUD;
* integração frontend/backend;
* APIs REST;
* manipulação de imagens;
* organização de projetos;
* versionamento com Git;
* deploy em nuvem.

---

## 🔮 Possíveis melhorias futuras

Algumas funcionalidades que podem ser adicionadas futuramente:

* 👤 cadastro de usuários;
* 🔐 login e autenticação;
* ❤️ lista de favoritos;
* ⭐ avaliação dos jogos;
* 📝 comentários;
* 📅 controle de data de aluguel e devolução;
* 💳 integração com pagamentos;
* 🤖 recomendações utilizando Inteligência Artificial;
* 🎮 integração com APIs públicas de games;
* 📊 dashboard administrativo;
* ☁️ migração do SQLite para PostgreSQL ou Supabase.

---

## 📚 Aprendizados

Durante o desenvolvimento deste projeto foram trabalhados conceitos como:

```text
Python
Streamlit
Flask
SQLite
Pillow
APIs REST
Git
GitHub
Render
Deploy
Manipulação de imagens
Estruturação de projetos
```

---

<div align="center">

## 🎮 GAME LIBRARY

**Encontre. Escolha. Alugue. Jogue.**

Desenvolvido com Python 🐍 + Streamlit 🎨 + SQLite 💾

</div>
