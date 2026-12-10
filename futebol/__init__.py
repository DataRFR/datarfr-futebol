"""Pacote "futebol": as ferramentas de análise do canal DataRFR.

Cada ciclo do canal adiciona um módulo novo aqui:

    dados.py        -> carregar os dados abertos da StatsBomb (base de tudo)
    mapa_chutes.py  -> Ciclo 1: mapa de chutes + xG
    rede_passes.py  -> Ciclo 2: rede de passes + passes progressivos
    radar.py        -> Ciclo 3: radar de jogador (percentis por 90 min)
    ranking.py      -> Ciclo 4: ranking com métricas ponderadas por arquétipo
"""
