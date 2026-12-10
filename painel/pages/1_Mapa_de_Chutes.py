"""Ciclo 1: Mapa de chutes + xG."""

import streamlit as st

from futebol import dados, mapa_chutes

st.set_page_config(page_title="Mapa de chutes", page_icon="🎯", layout="wide")
st.title("🎯 Mapa de chutes")
st.write("Escolha um jogo e veja onde saíram os chutes. O tamanho de cada ponto é o xG (a chance de virar gol).")


@st.cache_data
def carregar_competicoes():
    return dados.competicoes()


@st.cache_data
def carregar_partidas(competicao_id, temporada_id):
    return dados.partidas(competicao_id, temporada_id)


@st.cache_data
def carregar_chutes(partida_id):
    return dados.chutes(partida_id)


competicoes = carregar_competicoes()
competicoes["nome"] = competicoes["competition_name"] + " " + competicoes["season_name"]

col1, col2 = st.columns(2)
with col1:
    nomes = competicoes["nome"].tolist()
    padrao = nomes.index("FIFA World Cup 2022") if "FIFA World Cup 2022" in nomes else 0
    escolha = st.selectbox("Campeonato", nomes, index=padrao)
    comp = competicoes[competicoes["nome"] == escolha].iloc[0]

partidas = carregar_partidas(int(comp["competition_id"]), int(comp["season_id"]))
partidas = partidas.sort_values("match_date", ascending=False)
partidas["jogo"] = (
    partidas["match_date"] + " · " + partidas["home_team"] + " "
    + partidas["home_score"].astype(str) + " x " + partidas["away_score"].astype(str)
    + " " + partidas["away_team"]
)
with col2:
    jogo = st.selectbox("Jogo", partidas["jogo"].tolist())
partida_id = int(partidas.loc[partidas["jogo"] == jogo, "match_id"].iloc[0])

chutes = mapa_chutes.sem_disputa_de_penaltis(carregar_chutes(partida_id))

col3, col4 = st.columns(2)
with col3:
    time = st.radio("Time", sorted(chutes["team"].unique()), horizontal=True)
chutes_time = chutes[chutes["team"] == time]
with col4:
    jogador = st.selectbox("Jogador", ["Todos"] + sorted(chutes_time["player"].unique()))
selecao = chutes_time if jogador == "Todos" else chutes_time[chutes_time["player"] == jogador]

r = mapa_chutes.resumo(selecao)
m1, m2, m3 = st.columns(3)
m1.metric("Chutes", r["chutes"])
m2.metric("Gols", r["gols"])
m3.metric("xG", f"{r['xg']:.2f}")

fig, _ = mapa_chutes.desenhar_mapa_chutes(selecao, titulo=time if jogador == "Todos" else jogador)
st.pyplot(fig, width="content")

st.caption("Dados: StatsBomb Open Data (https://github.com/statsbomb/open-data)")
