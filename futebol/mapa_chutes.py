"""Ciclo 1: mapa de chutes + xG.

Exemplo:

    from futebol import dados, mapa_chutes

    chutes = dados.chutes(3869685)                       # final da Copa 2022
    messi = chutes[chutes["player"].str.contains("Messi")]
    fig, ax = mapa_chutes.desenhar_mapa_chutes(messi, titulo="Messi na final")

Cada ponto é um chute. O tamanho do ponto é o xG (a chance de aquele chute virar gol).
Gols aparecem preenchidos; os outros chutes aparecem vazados.
"""

import matplotlib.pyplot as plt
import pandas as pd
from mplsoccer import VerticalPitch

COR_FUNDO = "#0e1117"
COR_LINHAS = "#c7d5cc"
COR_GOL = "#2ecc71"
COR_CHUTE = "#e74c3c"


def sem_disputa_de_penaltis(chutes: pd.DataFrame) -> pd.DataFrame:
    """Remove a disputa de pênaltis (period 5), que não faz parte do jogo em si."""
    return chutes[chutes["period"] != 5]


def resumo(chutes: pd.DataFrame) -> dict:
    """Números rápidos: total de chutes, gols e xG somado."""
    return {
        "chutes": len(chutes),
        "gols": int((chutes["shot_outcome"] == "Goal").sum()),
        "xg": round(float(chutes["shot_statsbomb_xg"].sum()), 2),
    }


def desenhar_mapa_chutes(chutes: pd.DataFrame, titulo: str | None = None, ax=None):
    """Desenha os chutes de um jogador ou time no campo, com o tamanho de cada ponto pelo xG.

    chutes: tabela de chutes (saída de dados.chutes, filtrada como você quiser).
    titulo: texto opcional no topo.
    ax: eixo do matplotlib para desenhar dentro (útil para pôr dois mapas lado a lado).
    Devolve (fig, ax).
    """
    chutes = sem_disputa_de_penaltis(chutes)

    campo = VerticalPitch(
        pitch_type="statsbomb",
        half=True,
        pitch_color=COR_FUNDO,
        line_color=COR_LINHAS,
        pad_bottom=0.5,
    )
    if ax is None:
        fig, ax = campo.draw(figsize=(8, 7))
    else:
        campo.draw(ax=ax)
        fig = ax.figure
    fig.set_facecolor(COR_FUNDO)

    x = chutes["location"].str[0]
    y = chutes["location"].str[1]
    tamanho = chutes["shot_statsbomb_xg"] * 900 + 40
    gol = chutes["shot_outcome"] == "Goal"

    campo.scatter(x[~gol], y[~gol], s=tamanho[~gol], ax=ax,
                  facecolors="none", edgecolors=COR_CHUTE, linewidths=1.8, alpha=0.9, label="Chute")
    campo.scatter(x[gol], y[gol], s=tamanho[gol], ax=ax,
                  color=COR_GOL, edgecolors="white", linewidths=1.2, zorder=3, label="Gol")

    r = resumo(chutes)
    ax.text(40, 66, f"{r['chutes']} chutes  ·  {r['gols']} gols  ·  {r['xg']:.2f} xG",
            ha="center", va="center", color="white", fontsize=12)
    if titulo:
        ax.set_title(titulo, color="white", fontsize=16, pad=10)
    legenda = ax.legend(loc="lower left", facecolor=COR_FUNDO, edgecolor=COR_LINHAS, labelcolor="white")
    for marcador in legenda.legend_handles:
        marcador.set_sizes([80])  # bolinhas da legenda num tamanho fixo
    ax.text(78, 61.5, "Dados: StatsBomb", ha="right", color=COR_LINHAS, fontsize=8)
    return fig, ax
