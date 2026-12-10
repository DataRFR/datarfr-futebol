# ⚽ DataRFR Futebol

Análise de dados de futebol com Python e IA, do canal **DataRFR** no YouTube.

A ideia é simples: vamos construir **um grande painel de análise de futebol**, peça por peça, como um curso.
Cada ciclo de vídeos cria uma ferramenta nova, usa essa ferramenta em análises reais e, no fim, ela vira uma página do painel.

## 🗺️ Roteiro

Cada ciclo tem **1 tutorial** (construímos a ferramenta com ajuda de IA) e **~3 análises** usando essa ferramenta.

| Ciclo | Ferramenta | Página do painel | Análises |
|---|---|---|---|
| 0 | Trailer do canal | — | — |
| 1 | Mapa de chutes + xG | 🎯 Mapa de chutes | Messi no Barça · Final da Copa 2022 · Artilheiros da Euro 2024 |
| 2 | Rede de passes + passes progressivos | 🕸️ Rede de passes | a definir |
| 3 | Radar de jogador (percentis por 90 min) | 📡 Radar de jogador | a definir |
| 4 | Ranking com métricas ponderadas por arquétipo de posição | 🏆 Ranking por arquétipo | a definir |

## 📁 Como o projeto está organizado

```
futebol/        o pacote Python com as ferramentas (uma por ciclo)
  dados.py        carrega os dados abertos da StatsBomb
  mapa_chutes.py  Ciclo 1
  rede_passes.py  Ciclo 2
  radar.py        Ciclo 3
  ranking.py      Ciclo 4
painel/         o painel final (Streamlit)
  Inicio.py       página inicial
  pages/          uma página por ciclo
videos/         uma pasta por vídeo, com o notebook usado nele
```

## 🚀 Como rodar

Você precisa do [Python](https://www.python.org/downloads/) 3.10 ou mais novo.

```bash
# 1. Baixe o projeto
git clone https://github.com/DataRFR/datarfr-futebol.git
cd datarfr-futebol

# 2. Crie um ambiente virtual (opcional, mas recomendado)
python -m venv .venv
# Windows:      .venv\Scripts\activate
# Mac/Linux:    source .venv/bin/activate

# 3. Instale as bibliotecas
pip install -r requirements.txt

# 4. Abra o painel
streamlit run painel/Inicio.py

# ou abra os notebooks dos vídeos
jupyter notebook videos
```

Teste rápido no Python:

```python
from futebol import dados

dados.chutes(3869685)   # todos os chutes da final da Copa 2022
```

## 📊 Dados

Este projeto usa os dados abertos da **StatsBomb**. Eles são gratuitos, e quem publica análises com eles deve citar a StatsBomb como fonte e usar o logo dela (veja os [termos](https://github.com/statsbomb/open-data#terms--conditions)).

![StatsBomb](https://raw.githubusercontent.com/statsbomb/open-data/master/img/SB%20-%20Icon%20Lockup%20-%20Colour%20positive.png)

Dados: [StatsBomb Open Data](https://github.com/statsbomb/open-data). Obrigado à StatsBomb (Hudl) por disponibilizar os dados.

## 📄 Licença

O código está sob a licença [MIT](LICENSE). Os dados pertencem à StatsBomb e seguem os [termos dos dados abertos](https://github.com/statsbomb/open-data).
