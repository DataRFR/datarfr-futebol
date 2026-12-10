"""Painel DataRFR: a página inicial.

Para abrir o painel, rode no terminal (na pasta do projeto):

    streamlit run painel/Inicio.py

Cada ciclo do canal ganha uma página nova na pasta painel/pages/.
"""

import streamlit as st

from futebol import dados

st.set_page_config(page_title="Painel DataRFR", page_icon="⚽", layout="wide")

st.title("⚽ Painel DataRFR")
st.write(
    "Um painel de análise de futebol construído peça por peça no canal **DataRFR**. "
    "Cada ciclo de vídeos adiciona uma ferramenta nova. Escolha uma no menu ao lado."
)

st.subheader("O que vamos construir")
st.markdown(
    """
| Ciclo | Ferramenta | Status |
|---|---|---|
| 1 | Mapa de chutes + xG | 🔜 em breve |
| 2 | Rede de passes + passes progressivos | 🔜 em breve |
| 3 | Radar de jogador (percentis por 90 min) | 🔜 em breve |
| 4 | Ranking com métricas ponderadas por arquétipo | 🔜 em breve |
"""
)


@st.cache_data  # guarda o resultado para não baixar de novo a cada clique
def carregar_competicoes():
    return dados.competicoes()


st.subheader("Dados disponíveis")
tabela = carregar_competicoes()
st.dataframe(
    tabela[["competition_name", "season_name", "country_name"]].rename(
        columns={
            "competition_name": "Campeonato",
            "season_name": "Temporada",
            "country_name": "País",
        }
    ),
    hide_index=True,
)

st.caption("Dados: StatsBomb Open Data (https://github.com/statsbomb/open-data)")
