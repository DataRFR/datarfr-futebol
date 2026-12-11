# Prompts do vídeo 1: mapa de chutes com xG

Série **Futebol em Dados para Não Programadores** · canal DataRFR

Estes são todos os prompts que eu usei no vídeo, na mesma ordem. É só copiar e colar no [Claude](https://claude.ai).

**Como usar**

1. Abra o [Google Colab](https://colab.research.google.com) e crie um notebook novo (**Arquivo → Novo notebook**).
2. Abra o [Claude](https://claude.ai) em outra aba.
3. Mande os prompts um de cada vez. A cada resposta, copie o código para uma célula nova do Colab e rode com **Shift + Enter**.

A IA não responde sempre igual. Se o seu código ficar um pouco diferente do meu, mas funcionar, tudo certo. Se der erro, copie a mensagem de erro inteira, cole no Claude e escreva: *"Deu esse erro, o que eu faço?"*

---

## Prompt 0: contar para a IA quem você é

Mande uma vez, logo no começo. A resposta já traz o código para instalar as ferramentas.

```
Oi! Eu nunca programei. Quero aprender a analisar dados de futebol e vou usar o Google Colab. Vamos fazer um mapa de chutes com xG usando os dados gratuitos da StatsBomb. Me ajude um passo de cada vez: em cada resposta, me dê só um pedaço de código curto para colar numa célula do Colab e explique em português simples o que ele faz, como se eu viesse da educação física e não da computação. Espere eu pedir o próximo passo.
```

## Passo 1: achar o número do jogo

```
Passo 1: como eu descubro o número da final da Copa do Mundo 2022, Argentina x França, na StatsBomb? Quero ver quais campeonatos existem de graça e a lista de jogos da Copa 2022 para conferir o número.
```

Se ficar difícil achar a final no meio da lista:

```
São 64 jogos. Como eu acho a final mais rápido?
```

## Passo 2: baixar os lances da final

```
Passo 2: achei, o número da final é 3869685. Agora baixe todos os lances desse jogo e me mostre a tabela.
```

## Passo 3: só os chutes

```
Passo 3: dessa tabela, quero ficar só com os chutes. Mostre o tempo do jogo (a coluna period), o minuto, o time, o jogador, o resultado do chute e o xG.
```

## Passo 4: tirar a disputa de pênaltis

```
Passo 4: o period 5 é a disputa de pênaltis, certo? Tire esses chutes e me mostre quanto xG cada time teve no jogo.
```

## Passo 5: desenhar o campo

```
Passo 5: agora desenhe um campo de futebol vazio, só a metade do ataque, na vertical, usando o padrão de coordenadas da StatsBomb.
```

## Passo 6: os chutes no campo

```
Passo 6: coloque cada chute como uma bolinha no campo, no lugar de onde ele foi feito.
```

## Passo 7: o tamanho da bolinha é o xG

```
Passo 7: agora quero que o tamanho de cada bolinha mostre o xG: quanto maior a chance de gol, maior a bolinha.
```

## Passo 8: gols em verde

```
Passo 8: deixe os gols em verde, preenchidos, e os chutes que não entraram só com a borda vermelha. Coloque uma legenda no canto de baixo.
```

## Passo 9: a "receita" (função)

```
Passo 9: quero repetir esse mapa para cada time e jogador sem copiar tudo de novo. Transforme isso numa função que recebe os chutes e um título, e escreva no título quantos chutes, gols e xG foram. Por enquanto só crie a função, sem desenhar nenhum mapa ainda. Me explique o que é uma função de um jeito bem simples.
```

## Passo 10: os quatro mapas

```
Passo 10: agora use a função para desenhar quatro mapas, cada um numa célula separada: Argentina, França, Messi e Mbappé.
```

Se algum mapa sair com "0 chutes", o nome do jogador não bateu (a StatsBomb usa o nome completo, como "Lionel Andrés Messi Cuccittini"):

```
O mapa saiu com 0 chutes. Como eu vejo a lista com o nome exato de cada jogador?
```

## Passo 11 (bônus): outro jogo, Brasil x Croácia

```
Passo 11: agora quero fazer tudo de novo com Brasil x Croácia, das quartas de final da Copa 2022. Qual é o número desse jogo e o que eu preciso trocar no meu notebook? Me diga também o nome completo do Neymar e do Petković como estão na StatsBomb.
```

Depois de trocar, use **Ambiente de execução → Executar tudo** (ou Ctrl + F9) no Colab.

Ajuste opcional:

```
No título aparece "1 gols". Faça aparecer "1 gol" quando for só um.
```

---

*Dados: [StatsBomb Open Data](https://github.com/statsbomb/open-data).*
