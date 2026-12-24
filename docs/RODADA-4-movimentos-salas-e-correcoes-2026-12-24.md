# Rodada 4: movimentos medidos em vídeos reais, conserto das salas na TV e correções

24/Dez/2026. Continua a rodada 3 (`RODADA-3-kit-de-testes-e-correcoes-2026-12-23.md`). Onde discordar dela, vale esta.
Tudo aqui foi feito em laboratório, sem a TV e sem o celular do dono. O que é medição está marcado [medido]; o que é
leitura de página oficial, [oficial].

## 1. Resumo

1. **As salas dos jogos quebram na TV de 2021, e o conserto está pronto e testado** (seção 3). A causa é a biblioteca do
   servidor das salas, que o navegador da TV não consegue ler. Uma função de 30 linhas faz o mesmo serviço sem a biblioteca.
2. **Movimentos de jogo medidos em 48 gravações de gente de verdade** (seção 2). Pulo, agachar, joelho alto e "está se
   mexendo ou parado" funcionam com regras simples. Contar repetições com precisão ainda não.
3. **Ler o corpo 15 vezes por segundo dá quase o mesmo resultado que 30.** Com 10, piora um pouco. Isso folga o celular.
4. **As métricas da biblioteca de visão foram abertas** (seção 4): não levam imagem nem pontos do corpo. Continuam barradas.
5. **Samsung: correção.** A tabela oficial diz que as TVs de 2020 a 2026 têm WebRTC (seção 5). A rodada 3 dizia o contrário.
6. **Kit de testes 0.2.0** ganhou o teste guiado de rosto e mãos, de perto e a 2 metros (seção 6).

## 2. Movimentos de jogo em vídeos reais [medido]

**De onde vieram os vídeos.** Conjunto público QEVD-FIT-COACH (Qualcomm, licença só para pesquisa): 48 sessões de ginástica
guiada, uma pessoa por vez, corpo inteiro, 640×360, 30 quadros por segundo, com o nome de cada exercício marcado no tempo.
Nada do conjunto entrou no repositório; só os números somados.

**Como foi medido.** O leitor de corpo (MediaPipe 1.5.0, modelo leve, o mesmo do kit) leu cada quadro e ficaram só os
pontos. Os detectores rodaram em cima dos pontos, olhando só o passado, como num jogo. Os limites foram afinados em 12
sessões e conferidos nas outras 36, que não foram usadas para afinar. Os programas estão em `laboratorio-2026-12-24/`.

**O leitor achou o corpo em 97,8 % dos quadros** (pior sessão: 80,9 %).

### As regras que funcionaram

Todas as medidas são divididas pelo tamanho do tronco (ombros até quadril), para valer perto ou longe da câmera.

| Movimento | Regra | Limite usado |
|---|---|---|
| Régua (tronco) | maior valor recente, não a média | dobrar o corpo encurta o tronco na imagem e estragava tudo |
| Chão | o ponto mais baixo que um pé tocou nos últimos 2 s | — |
| Pulo | os **dois** pés acima do chão, com o quadril na altura de pé | 0,12 tronco |
| Agachar | quadril desce em relação à altura de pé, com pé no chão | 34 % |
| Joelho alto | uma coxa "encurta" na imagem e a outra não | 45 %, diferença de 25 % |
| Braços para cima | os dois punhos acima dos ombros; desarma quando descem até o quadril | — |
| Energia | velocidade média de punhos e tornozelos | troncos por segundo |

### O que cada detector dispara em cada exercício

Eventos a cada 10 segundos, mediana, nas 36 sessões de conferência, a 30 leituras por segundo.

| Exercício | trechos | pulo | agachar | braços para cima | joelho alto | energia |
|---|---|---|---|---|---|---|
| Pular corda no ar | 18 | **9,4** | 0 | 0 | 0 | 1,46 |
| Polichinelo | 14 | 4,9 | 0 | **4,5** | 0 | 2,41 |
| Joelho alto | 6 | 3,8 | 0 | 0 | **12,7** | 1,71 |
| Chute em pé | 7 | 1,6 | 0 | 0 | 9,1 | 1,58 |
| Agachamento com soco | 8 | 1,3 | **2,9** | 0,4 | 0 | 1,03 |
| Agachamento (todas as 48 sessões) | 9 | 1,0 | **2,5** | 0 | 0 | 0,42 |
| Calcanhar no bumbum | 11 | 5,7 | 0 | 0 | 6,4 | 2,16 |
| Tocar o chão | 6 | 7,1 | 4,6 | 0 | 0 | 1,51 |
| Inclinar o tronco (parado) | 22 | 0,5 | 0 | 0 | 0 | 0,31 |
| Alongar o braço (parado) | 23 | 0,5 a 0,7 | 0 | 0 a 0,4 | 0 | 0,43 |
| Tocar a ponta do pé | 12 | 1,4 | 0 | 0 | 0 | 0,33 |
| Flexão no chão | 4 | 1,2 | 1,0 | 1,6 | 0,5 | 0,48 |

**Como ler.** Agachar e joelho alto quase não disparam fora de hora. O pulo ainda dispara cerca de uma vez a cada 20
segundos com a pessoa parada, e muito em "tocar o chão" e "calcanhar no bumbum" (a pessoa de fato tira os pés do chão ou
o leitor perde o pé). Chute em pé é lido como joelho alto: para um jogo de criança isso não atrapalha. Exercícios no chão
(flexão, prancha) confundem tudo e ficam fora do alcance.

### Mexendo ou parado ("modo energia")

Um número só, a velocidade de punhos e tornozelos. Com o limite em **1,0 tronco por segundo**: 80 % dos trechos agitados
reconhecidos e 3 % dos calmos confundidos (88 e 73 trechos). Com 0,8: 83 % e 8 %. É a leitura mais robusta de todas e
serve para o "modo energia" da pendência 16.

### 30, 15 ou 10 leituras por segundo

| Detector, no exercício dele | 30 por segundo | 15 | 10 |
|---|---|---|---|
| Pulo, pulando corda | 9,4 | 9,3 | 8,4 |
| Joelho alto | 12,7 | 11,9 | 11,6 |
| Agachar | 2,5 | 2,5 | 2,0 |
| Braços para cima, polichinelo | 4,5 | 4,5 | 4,0 |

**Conclusão: 15 leituras por segundo bastam para gesto de jogo.** Isso combina com a ideia de descer de degrau quando o
celular esquenta (pendência 26).

### Contar repetições: ainda não

Comparação com uma contagem "com calma" (o trecho inteiro, suavizado, feita depois; não é contagem de pessoa):

| Exercício | detector | erro |
|---|---|---|
| Polichinelo | braços para cima | 13 % |
| Polichinelo | braços para cima **e** pés afastados | 29 % |
| Agachamento | agachar | 35 % (conta de menos) |
| Pular corda | pulo | 55 % (conta de menos: pulinho baixo não passa do limite) |

O detector ao vivo serve para **"fez o gesto"** (disparar uma ação no jogo), não para **"fez 20"**. Exigir os pés afastados
no polichinelo piorou; só os braços basta. Quem precisar de contagem vai precisar de outra técnica (picos do sinal com um
pequeno atraso), a testar.

### Limites desta medição

- São **adultos**, num laboratório claro, de frente, uma pessoa só. Criança, sala escura, duas pessoas e câmera de lado
  não foram medidos. Os vídeos que o dono gravar em casa (pendência 30) continuam valendo mais.
- Os vídeos estão gravados deitados; foram girados antes da leitura. Sem girar, o leitor ainda acha a pessoa, mas os
  detectores que usam "em cima" e "embaixo" erram.
- A contagem de referência é de máquina, não de pessoa. Os poucos números ditos pelo treinador no vídeo
  não bastam para medir.
- A ferramenta de repetir gravações (pendência 24) existe agora em Python, para o laboratório. A versão em JavaScript,
  que roda os detectores do próprio motor, continua por fazer.

## 3. As salas dos jogos na TV de 2021: causa e conserto [medido]

**O defeito.** No Chromium 79 (o navegador da TV LG de 2021), a tela "Esta é a TV" da Bagunçolândia mostra o código e, em
seguida, "Sem conexão com o servidor de pareamento". Erro registrado: `SyntaxError: Unexpected token '='` em
`libs/supabase.js`. A biblioteca usa JavaScript que esse navegador não entende, então nem chega a carregar. Vale para
todos os jogos que usam `sala-rede.js`.

**O conserto.** Trocar, dentro do `sala-rede.js` do repositório `kids`, a função `abrirServidor` por uma que fala direto
com o servidor (WebSocket), sem a biblioteca. Mesmo servidor, mesmo canal, mesmas mensagens. Está em
`laboratorio-2026-12-24/proposta-sala-sem-biblioteca.js` (sem endereço e sem chave: usa as variáveis que o arquivo já tem).

**O que foi testado, no servidor de verdade:**

| Teste | Resultado |
|---|---|
| TV (Chromium 79, arquivo novo) ↔ celular (navegador atual, arquivo novo) | mensagens chegam nos dois sentidos; a mensagem inválida é barrada |
| TV com o arquivo novo ↔ celular **ainda com a biblioteca antiga** | conversam normalmente (dá para trocar aos poucos) |
| Bagunçolândia, tela da TV no Chromium 79, arquivo original | "Sem conexão…" |
| Bagunçolândia, tela da TV no Chromium 79, arquivo novo | "Esperando celulares…", zero erros |
| Jogo inteiro: TV no Chromium 79 + celular atual com câmera de mentira | o celular entra ("Ao vivo na TV"), a TV mostra o jogador conectado e o vídeo toca |

**O que falta.** (a) Rodar os testes do próprio repositório `kids`: o `teste/sala-rede.test.js` simula a biblioteca e
precisa ser reescrito para simular o WebSocket; (b) tirar `libs/supabase.js` das páginas e do `sw.js` de cada jogo;
(c) conferir na TV de verdade. Isso é trabalho da conversa do `kids`; esta conversa não tem permissão de escrita lá.
O Chromium 79 também avisa que não conhece `'wasm-unsafe-eval'` na regra de segurança da página; é só aviso.

## 4. O que vai nas métricas da biblioteca de visão [medido]

O pacote de cerca de 90 bytes que a biblioteca manda ao Google foi aberto (versão 1.5.0). Leva: o código do tipo de
registro, a versão da biblioteca, o tipo de tarefa (corpo), o tempo de carga, o tempo médio de cada leitura, o período
(cerca de 30 s), quantos quadros foram lidos e quantos foram descartados. **Não leva imagem, pontos do corpo nem
identificador de pessoa.** O pedido, como qualquer pedido de navegador, mostra ao servidor o endereço da página e o IP.

A regra da pendência 28 continua: barrar. Motivo: público infantil, e a promessa "nada sai do aparelho" tem que ser
verdade literal. Os seis jogos de câmera já barram.

## 5. Samsung: correção da rodada 3 [oficial]

A tabela "Web Engine Specifications" da Samsung, olhada em captura de tela (as células são mescladas, por isso a leitura
automática errou): **WebRTC "Yes" para 2026 e para 2020 a 2025; "Yes (partially)" para 2019; "No" para 2018 e anteriores.**
Portanto as TVs Samsung de 2021 e 2022 têm WebRTC documentado. O item 9 da seção 3 da rodada 3 foi corrigido. O
retransmissor continua sendo a base, e o canal direto é o ganho.

## 6. Kit de testes 0.2.0

Publicado em `FeatureTesting/camtv-fase0/`. Novo passo **3b: rosto e mãos**, guiado, com pausa para se afastar:
boca aberta, sorriso, piscar, sobrancelha, bochecha, bico e inclinar a cabeça, de perto e a 2 metros; mão aberta, punho,
joinha e "V", de perto e a 2 metros. Ensaiado com câmera de mentira até o fim, sem erro. No ensaio, com a pessoa de
corpo inteiro e longe (640×360), o leitor de rosto não achou rosto nenhum: é o esperado e é exatamente a pergunta que o
teste a 2 metros responde no celular de verdade.

## 7. O que continua sem resposta

| Pergunta | Quem responde |
|---|---|
| Tudo do kit (pendência 30): velocidade no S24, canal direto na TV, rosto e mãos a 2 m | o dono, 15 minutos |
| Os mesmos detectores com criança, em casa | gravações de pontos feitas com o kit |
| Contagem de repetições | outra técnica, a testar |
| WebRTC só de dados na TV LG | o kit |
