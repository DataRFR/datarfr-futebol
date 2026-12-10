"""Carregar os dados abertos da StatsBomb.

Este é o ponto de partida de todas as ferramentas. Exemplo:

    from futebol import dados

    dados.competicoes()                      # lista de campeonatos disponíveis
    dados.partidas(43, 106)                  # jogos da Copa do Mundo 2022
    dados.eventos(3869685)                   # todos os eventos da final da Copa 2022
    dados.chutes(3869685)                    # só os chutes da final

Dados: StatsBomb Open Data (https://github.com/statsbomb/open-data)
"""

import warnings

import pandas as pd
from statsbombpy import sb

# Sem login, a statsbombpy avisa que está usando os dados abertos. Já sabemos disso :)
warnings.filterwarnings("ignore", module="statsbombpy")


def competicoes() -> pd.DataFrame:
    """Lista todos os campeonatos e temporadas com dados abertos."""
    return sb.competitions()


def partidas(competicao_id: int, temporada_id: int) -> pd.DataFrame:
    """Lista os jogos de um campeonato em uma temporada."""
    return sb.matches(competition_id=competicao_id, season_id=temporada_id)


def eventos(partida_id: int) -> pd.DataFrame:
    """Todos os eventos (passes, chutes, desarmes...) de um jogo."""
    return sb.events(match_id=partida_id)


def chutes(partida_id: int) -> pd.DataFrame:
    """Só os chutes de um jogo, já com o xG da StatsBomb."""
    ev = eventos(partida_id)
    return ev[ev["type"] == "Shot"].reset_index(drop=True)


def passes(partida_id: int) -> pd.DataFrame:
    """Só os passes de um jogo."""
    ev = eventos(partida_id)
    return ev[ev["type"] == "Pass"].reset_index(drop=True)
