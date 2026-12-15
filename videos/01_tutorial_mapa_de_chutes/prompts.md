# Prompts do vídeo 1: mapa de chutes com xG (final da Copa de 2022)

Série **Futebol em Dados para Não Programadores** · canal DataRFR

Estes são os textos que eu usei com o Claude no vídeo, na mesma ordem e do jeito que aparecem na tela. Você não precisa saber programar. O tempo ao lado de cada passo é o momento em que ele aparece no vídeo.

**Como usar**

1. Abra o [Google Colab](https://colab.research.google.com) e crie um notebook novo (**Arquivo → Novo notebook**).
2. Abra o [Claude](https://claude.ai) em outra aba.
3. Mande os prompts um de cada vez. A cada resposta, copie o código para uma célula nova do Colab e rode com **Shift + Enter**. Só vá para o próximo depois que o código rodar.

A IA não responde sempre igual: ela pode numerar os passos de outro jeito e o código pode sair um pouco diferente do meu. Se funcionar, tudo certo. Se der erro, copie a mensagem de erro inteira, cole no Claude e escreva: *"Deu esse erro, o que eu faço?"*

---

## Começo: contar para a IA quem você é (5:43)

Mande uma vez, logo no começo. A resposta já traz o código para instalar as ferramentas.

```
Oi! Eu nunca programei. Quero aprender a analisar dados de futebol e vou usar o Google Colab. Vamos fazer um mapa de chutes com xG usando os dados gratuitos da StatsBomb. Me ajude um passo de cada vez: em cada resposta, me dê só um pedaço de código curto para colar numa célula do Colab e explique em português simples o que ele faz, como se eu viesse da educação física e não da computação. Espere eu pedir o próximo passo.
```

## Passo 1: descobrir o número da final (10:05)

```
Passo 1: como eu descubro o número da final da Copa do Mundo 2022, Argentina x França, na StatsBomb? Quero ver quais campeonatos existem de graça e a lista de jogos da Copa 2022 para conferir o número.
```

## Passo 2: ver a lista de jogos da Copa (13:37)

```
Passo 2: competition_id = 43 e season_id = 106. vamos ver a lista de partidas desse campeonato
```

## Passo 3: baixar todos os lances da final (15:17)

```
Passo 3: achei, o número da final é 3869685. Agora baixe todos os lances desse jogo e me mostre a tabela.
```

## Passo 4: ficar só com os chutes (17:33)

```
Passo 4: dessa tabela, quero ficar só com os chutes. Mostre o tempo do jogo (a coluna period), o minuto, o time, o jogador, o resultado do chute e o xG.
```

## Passo 5: tirar a disputa de pênaltis (21:27)

```
Passo 5: o period 5 é a disputa de pênaltis, certo? Tire esses chutes e me mostre quanto xG cada time teve no jogo.
```

## Passo 6: desenhar o campo (22:54)

```
Passo 6: agora desenhe um campo de futebol vazio, só a metade do ataque, na vertical, usando o padrão de coordenadas da StatsBomb.
```

## Passo 7: colocar os chutes no campo (23:48)

```
Passo 7: coloque cada chute como uma bolinha no campo, no lugar de onde ele foi feito.
```

## Passo 8: tamanho da bolinha = chance de gol (24:41)

```
Passo 8: agora quero que o tamanho de cada bolinha mostre o xG: quanto maior a chance de gol, maior a bolinha.
```

## Passo 9: gols em verde e legenda (25:32)

```
Passo 9: deixe os gols em verde, preenchidos, e os chutes que não entraram só com a borda vermelha. Coloque uma legenda no canto de baixo.
```

## Passo 10: a "receita" (função) (26:49)

```
Passo 10: quero repetir esse mapa para cada time e jogador sem copiar tudo de novo. Transforme isso numa função que recebe os chutes e um título, e escreva no título quantos chutes, gols e xG foram. Por enquanto só crie a função, sem desenhar nenhum mapa ainda. Me explique o que é uma função de um jeito bem simples.
```

## Passo 11: os quatro mapas (28:50)

```
Passo 11: agora use a função para desenhar quatro mapas, cada um numa célula separada: Argentina, França, Messi e Mbappé.
```

Se algum mapa sair com "0 chutes", o nome do jogador não bateu (a StatsBomb usa o nome completo, como "Lionel Andrés Messi Cuccittini"):

```
O mapa saiu com 0 chutes. Como eu vejo a lista com o nome exato de cada jogador?
```

## Passo 12 (bônus): outro jogo, Brasil x Croácia (38:20)

No vídeo aparece só a resposta do Claude. O texto que eu mandei foi este:

```
Passo 12: agora quero fazer tudo de novo com Brasil x Croácia, das quartas de final da Copa 2022. Qual é o número desse jogo e o que eu preciso trocar no meu notebook? Me diga também o nome completo do Neymar e do Petković como estão na StatsBomb.
```

Depois de trocar, use **Ambiente de execução → Executar tudo** (ou Ctrl + F9) no Colab.

---

## Números usados no vídeo

| O que é | Nome no código | Número |
|---|---|---|
| Copa do Mundo | `competition_id` | 43 |
| Edição de 2022 | `season_id` | 106 |
| Final: Argentina x França | `match_id` | 3869685 |
| Quartas de final: Brasil x Croácia | `match_id` | 3869420 |

---

*Dados: [StatsBomb Open Data](https://github.com/statsbomb/open-data).*
