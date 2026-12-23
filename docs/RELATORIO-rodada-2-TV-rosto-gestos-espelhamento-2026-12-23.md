# Relatório, rodada 2: TV, rosto, braços e gestos, espelhamento (23/Dez/2026)

> **Leia junto:** `RODADA-3-kit-de-testes-e-correcoes-2026-12-23.md` corrige pontos deste relatório (lei, BTV, stick,
> patentes, Cast) depois da conferência nas fontes originais. Onde os dois discordarem, vale a rodada 3.

Segunda pesquisa do Motor CamTV. Completa o relatório de 19/Nov/2026 (`RELATORIO-motor-de-pose-TV-LG-2026-11-19.md`), sem
repetir o que ele já decidiu. Pedido do dono: pesquisa extensa sobre TV, reconhecer movimento pela câmera (rosto, braços) e
espelhar coisas na TV.

**Como ler as marcas:** **[medido]** = testado nesta sessão, numa máquina de laboratório (não na TV nem no celular reais);
**[fonte]** = lido na fonte citada; **[2ª mão]** = só em fonte secundária ou resumo de busca; **[estimativa]** = conta ou
julgamento nosso, sem medição. Nada aqui é aconselhamento jurídico ou médico.

**O que não foi feito:** nenhum teste na TV LG nem no Galaxy S24 do dono. Nenhum código do motor foi escrito. Os preços
foram vistos em anúncios em 23/Dez/2026 e mudam.

---

## 1. Resumo em uma página

1. **Achamos, com teste, um motivo concreto para os jogos atuais não funcionarem na TV de 2021.** A biblioteca do Supabase
   que a Bagunçolândia e a Dança na Sala carregam usa escrita de JavaScript que o navegador da TV (Chromium 79) não entende.
   A página abre, mas o código da "sala" morre na primeira linha, então a TV nunca pareia. [medido]
2. **Os dois "canos" funcionam entre um navegador de 2021 e um de hoje.** No laboratório, um Chromium 79 e um Chromium atual
   trocaram 300 pacotes de pose a 30 por segundo, sem perda, tanto pelo retransmissor quanto direto (WebRTC), sem precisar
   mexer no texto da negociação. Falta provar o mesmo na TV de verdade. [medido]
3. **Existe relato público de WebRTC funcionando numa LG da mesma série (50UP7750PSB, webOS 6).** A frase da LG ("só para
   parceiros") é política de suporte; a função existe no aparelho. Canal de dados puro ainda não foi relatado por ninguém. [fonte]
4. **Rosto: dá para fazer, e bem, com a mesma família de biblioteca já escolhida.** Boca aberta, sorriso, piscar,
   sobrancelha, inclinar e virar a cabeça servem de controle de jogo; maquiagem e cor de cabelo sobre o rosto também.
   **Reconhecer quem é a pessoa (identidade) não deve ser feito**: erra mais justamente em criança e é o ponto mais
   arriscado na lei brasileira. [fonte]
5. **Braços e corpo: montamos uma tabela de 17 movimentos de jogo** (andar no lugar, pular, agachar, bater palma, girar,
   estátua...) com o sinal a medir e os números de partida. Os números são ponto de partida, não verdade: precisam de
   gravações para afinar. [estimativa, com base na literatura]
6. **Espelhar a tela é sempre mais lento que desenhar na própria TV.** Medições acadêmicas (2015) dão cerca de 100 a 250 ms
   para AirPlay e Miracast. Serve para desfile e maquiagem, não para corrida. O cabo USB-C → HDMI (R$ 46 a 65) não tem esse
   atraso. [fonte]
7. **O melhor "cérebro de TV" barato é um stick com Google TV** (Xiaomi TV Stick 4K 2ª geração, cerca de R$ 510 a 684):
   navegador moderno, serve para qualquer TV com HDMI, inclusive a dos clientes. A LG de 2021 fica no Chromium 79 para
   sempre: o programa de atualização da LG começa nos modelos de 2022. [fonte]
8. **A caixa BTV B13 deve ficar fora do projeto.** A marca está na lista de aparelhos não homologados que a Anatel persegue,
   e há alerta oficial de vírus (BadBox 2.0) em caixas desse tipo. [2ª mão]
9. **Um modelo de IA mais forte ajuda na oficina, não na hora do jogo.** Testes de 2026 mostram os melhores modelos acertando
   só 42 % ao contar flexões em vídeo e julgando postura quase no chute. O caminho bom: o celular mede (números), a IA só
   escreve a frase; e a IA ajuda a montar regras, testes e gravações. [fonte]
10. **Lei: o Decreto do ECA Digital presume que jogo é acessado por criança.** Um jogo sem cadastro, sem anúncio, sem chat,
    sem compra e com a imagem ficando no aparelho já cumpre o espírito da lei; o que falta é o aviso aos pais. [fonte / 2ª mão]

---

## 2. O que foi testado nesta sessão (laboratório)

Material em `docs/laboratorio-2026-12-23/`. Usamos um **Chromium 79.0.3945** (a mesma geração do navegador da LG de 2021,
versão de computador) e um Chromium atual. **Limite honesto:** o navegador de computador não é o da TV. A LG pode ter
desligado funções no aparelho. Isto reduz dúvida, não substitui a fase 0 na TV.

### 2.1 O que o Chromium 79 entende

| Funciona [medido] | Não funciona [medido] |
|---|---|
| `class` com campos, `async/await`, `import()` dinâmico, `<script type="module">` | `?.` e `??` (e `??=`), `replaceAll`, `Array.at`, `Promise.any`, `structuredClone` |
| WebSocket, `fetch`, WebRTC (`RTCPeerConnection` e canal de dados) | `gap` em flex, `aspect-ratio`, `:has()`, `:is()`, `:where()`, `inset`, `dvh`, container queries |
| WebGL 1 e 2, WebAssembly, Web Audio, IndexedDB, service worker, cache | WebAssembly SIMD, WebGPU, Wake Lock, `requestVideoFrameCallback` |
| Vídeo VP9 e AV1, imagem WebP, Gamepad, `clamp()`, grid, variáveis CSS | `await` solto no topo de um módulo; vídeo H.264 (só neste Chromium de laboratório, a TV tem) |

Consequências práticas:

- **A TV não consegue rodar o MediaPipe novo.** Desde a versão 1.2.2 ele exige WebAssembly SIMD [fonte], que o Chromium 79
  não tem [medido]. Isso confirma o desenho: a câmera e a leitura ficam no celular; a TV só desenha.
- **O lado da TV precisa de uma checagem automática** que rode os arquivos no Chromium 79 e acuse erro de sintaxe. Uma única
  `?.` numa biblioteca de terceiros derruba a página inteira, sem aviso na tela.

### 2.2 Os jogos atuais no Chromium 79

| Página | Abre? | Erro de script no Chromium 79 [medido] |
|---|---|---|
| Estante do Bolinho de Chuva | sim | nenhum |
| Bagunçolândia | sim | **`libs/supabase.js`: erro de sintaxe** (o arquivo tem `?.` e `??`); a sala não funciona |
| Dança na Sala | sim | **mesmo erro**; a sala não funciona |
| Purpurina, Vruuum!, Peluqueria, Rabiscolândia, Glub Glub | sim | nenhum erro de script (só avisos) |
| Exemplos do `motor-pixel` (cena 3D, mapa do corpo) | sim | **erro de sintaxe** (`await` solto no topo do módulo) |

Leitura: a pendência 60 do `kids` ("nenhum funcionou") tem pelo menos uma causa certa e simples. Não é a única possível
(rede, cota, WebRTC na TV), mas é a primeira a corrigir, e é barata: usar na TV uma versão da biblioteca escrita para
navegador antigo, ou não usar a biblioteca do lado da TV (um WebSocket simples basta).

### 2.3 Celular ↔ TV pelos dois canos

Página "celular" no Chromium atual, página "TV" (escrita em JavaScript antigo) no Chromium 79, mesma máquina.
Pacote de 237 bytes (33 pontos + confiança), 30 por segundo, 300 pacotes por cano.

| Cano | Entregues | Ida e volta, mediana | 95 % abaixo de | Observação |
|---|---|---|---|---|
| Retransmissor (WebSocket) | 300 de 300 | 1,8 ms | 6,4 ms | sem rede no meio: mede só o custo dos navegadores |
| Direto (canal de dados WebRTC) | 300 de 300 | 2,0 ms | 4,5 ms | abriu em 39 ms; **não precisou** remover `a=extmap-allow-mixed` |

A TV de laboratório desenhou os 33 pontos em canvas a 60 quadros por segundo durante o teste. Os tempos reais terão a rede
da casa somada; o que o teste prova é compatibilidade, não velocidade.

---

## 3. Televisão: o que mudou no nosso entendimento

### 3.1 A LG de 2021 fica onde está

- Motor por ano na LG: webOS 6 = Chromium 79; 22 = 87; 23 = 94; 24 = 108; 25 = 120; 26 = 132. A LG não troca o motor dentro
  de uma mesma versão. [fonte: webostv.developer.lge.com, especificações do motor web]
- O programa de atualização "Re:New" começa nos modelos de 2022. A UP7750 não entra. [2ª mão]
- Google Cast chegou às LG com webOS 24 (modelos 2022/2023 em diante, Brasil incluído). A UP7750 não tem. [2ª mão]
- Samsung, para comparar: 2021 = M76; 2022 = M85; 2023 = M94; 2024 = M108; 2025 = M120; 2026 = M130. [fonte: developer.samsung.com]

### 3.2 WebRTC na LG: a evidência

| Fonte | Aparelho | O que diz |
|---|---|---|
| Funcionário da LG, fórum, 07/Jan/2026 | geral | "WebRTC só está disponível para apps de parceiros contratados" [fonte] |
| Fórum LG, 2023 | webOS 6.3.2, navegador da TV | Google Meet e exemplos funcionam, mas a câmera só é liberada para sites do Google; ninguém testou canal de dados puro [fonte] |
| Mesmo fórum | webOS antigo ↔ Chrome 110 | a negociação falhou e foi resolvida apagando a linha `a=extmap-allow-mixed` [fonte] |
| Repositório público `Videollamada-LG-app` | **LG 50UP7750PSB, webOS 6, app instalado, Chrome 79** | chamada de vídeo por WebRTC funcionando; tiveram de tirar `?.` da biblioteca [fonte] |
| Nosso laboratório | Chromium 79 de computador | canal de dados abriu sem ajuste [medido] |

Conclusão: a chance de o canal direto funcionar na TV do dono é boa. O que a LG bloqueia de fato no navegador é câmera e
microfone, e nós não usamos nenhum dos dois na TV. Loja é outra conversa: um app que dependa de WebRTC pode ser recusado.

### 3.3 Fazer a TV abrir o jogo sozinha: não há atalho

- A TV LG tem um protocolo próprio de segunda tela (SSAP, portas 3000/3001) que abre o navegador numa página e até troca
  mensagens com um app. Só programa instalado (Android nativo, computador) consegue falar com ele. **Página de celular não
  consegue**: conexão insegura, certificado próprio da LG e a nova trava de rede local do Chrome (desde a versão 147,
  abril/2026). [fonte]
- Samsung (portas 8001/8002) e DIAL caem na mesma parede. [fonte / 2ª mão]
- Todos os produtos grandes fazem igual: a TV mostra um QR code e a conversa passa pela nuvem (jogos da Netflix na TV,
  Amazon Luna, Jackbox). Ninguém depende de achar a TV pela rede da casa a partir de uma página. [fonte / 2ª mão]

Escada realista para o dono e para clientes: (1) app instalado ou página favorita na TV mostrando QR + código; (2) endereço
curto digitado uma vez; (3) mais tarde, se valer, um ajudante Android nativo.

### 3.4 Retransmissor: o mais barato que aguenta

| Opção | Grátis | Depois do grátis | Observação |
|---|---|---|---|
| **Cloudflare Durable Objects (WebSocket)** | 100 mil requisições/dia; mensagens recebidas contam 20 por 1 | US$ 0,15 por milhão de requisições + tempo de uso | 1 objeto por sala [fonte: developers.cloudflare.com, 11/Dez/2026] |
| Cloudflare TURN (ajuda o WebRTC a atravessar redes difíceis) | 1.000 GB/mês | US$ 0,05 por GB | credencial curta gerada por um Worker [fonte] |
| Supabase Realtime (o atual) | 100 mensagens/s no projeto, 200 conexões | Pro: 2.500/s; cobra por envio e por destinatário | bom para parear, caro como cano contínuo [fonte / 2ª mão] |
| Ably, Pusher, PubNub | cotas pequenas | não conferido | sem vantagem clara |
| Servidor próprio na VPS | — | já pago | só depois de medir o atraso a partir do Brasil |

Conta nossa, com os preços oficiais acima [estimativa]:

- Uma sala a 30 mensagens/s gasta 5.400 requisições por hora. O plano grátis cobre **cerca de 18 horas de sala por dia**.
- No plano pago: cerca de US$ 0,0066 por hora de sala. **50 salas, 2 horas por dia, o mês inteiro ≈ US$ 15** (mais a
  mensalidade base do plano, não conferida).
- A mesma carga no Supabase Realtime custaria cerca de 80 vezes mais.

Regra de custo zero da plataforma: o desenho usa o grátis; o pago fica documentado e desligado.

### 3.5 Estratégia de conexão recomendada

1. Os dois lados abrem primeiro o retransmissor. O jogo começa nele, na hora.
2. Em paralelo tentam o canal direto (só dados, criado pela TV).
3. Se o direto abrir em até 3 s e for mais rápido, os pacotes de pose passam para ele; o retransmissor fica de reserva quente.
4. Se o direto cair ou ficar 500 ms mudo, volta ao retransmissor sem o jogo parar.
5. Ajuste do canal direto: sem ordem e sem reenvio (pacote velho de pose não serve). Eventos que não podem se perder vão
   por um canal confiável.
6. Batida de coração a cada 1 s para medir atraso e acertar os relógios.

Segurança para jogo de criança [fonte: OWASP, folha de segurança de WebSocket; mitigações são estimativa nossa]:

- Código de 4 letras é só o endereço da sala, nunca o segredo. O QR leva um bilhete assinado de uso único.
- Entrou digitando o código? A TV pergunta "Jogador 2 quer entrar, pode?".
- A sala fecha para novos depois que o jogo começa, e o código vence em minutos.
- O retransmissor só aceita pacotes de tamanho e tipo conhecidos. Nenhum texto, nome ou imagem viaja do celular para a TV;
  assim um estranho não consegue pôr conteúdo na tela de uma criança.
- Bilhete vai na primeira mensagem, não no endereço. Limite de mensagens por conexão.

---

## 4. Espelhar: números e opções

### 4.1 Atraso medido (fontes)

| Tecnologia | Atraso | Fonte |
|---|---|---|
| AirPlay (MacBook → Apple TV) | 98 ms em média | Hsu et al., ACM TOMM 2015 [fonte, lido no gráfico] |
| Miracast (notebook → adaptador) | 172 ms em média | mesmo estudo [fonte] |
| Chromecast, aba do Chrome | 970 ms em média | mesmo estudo, Chromecast de 1ª geração [fonte] |
| Miracast, limite da certificação | não passar de 250 ms | Wi-Fi Alliance, visão técnica (2017) [fonte] |
| Android "transmitir tela" → Chromecast | cerca de 260 ms | Android Police, 2014 [fonte] |
| Envio feito para jogo (GamingAnywhere) | 52 ms | mesmo estudo de 2015 [fonte] |

Não achamos medição séria de 2018 para cá, nem do AirPlay 2 numa LG, nem do Smart View ou do DeX sem fio. Leitura
[estimativa]: em Wi-Fi bom de 5 GHz, espelhar custa de 100 a 250 ms.

### 4.2 Opções para a casa do dono, hoje

| Opção | Atraso | Custo | Para uma criança de 5 anos | Cliente consegue repetir? |
|---|---|---|---|---|
| Smart View (espelhar o S24) | 100 a 250 ms | R$ 0 | médio: cai, o celular tem de ficar aceso | só Android com TV Miracast |
| DeX sem fio | igual | R$ 0 | ruim | não |
| **Cabo USB-C → HDMI** | só o da TV | R$ 46 a 65 (R$ 250 com entrada de carregador) | bom, mas o celular fica preso | parte dos celulares |
| Endereço no navegador da LG | nenhum de transporte | R$ 0 | ruim de começar (digitar) | sim, se o código servir no Chromium 76/79 |
| App na LG em modo desenvolvedor | nenhum | R$ 0 | bom depois de instalado; vence em 1.000 h | não |
| **Stick Google TV + navegador** | nenhum; motor moderno | R$ 510 a 684 | o melhor, com ícone na tela inicial | **sim** |
| Notebook no HDMI + celular de controle | nenhum | R$ 0 | bom com adulto | sim, quem tem notebook |
| Caixa BTV | — | — | — | **não usar** |

Detalhes úteis [fonte, salvo marca]:

- O Galaxy S24 solta imagem pelo USB-C com adaptador comum, até 4K 60 Hz, e no DeX a tela da TV fica separada da do celular.
- No One UI 8 o DeX foi refeito sobre o modo desktop do Android 16 e perdeu funções (por exemplo, abrir sozinho no HDMI). [2ª mão]
- Evitar adaptador só 1080p ou limitado a 4K 30 Hz.
- O caminho "a página abre uma janela na TV sozinha" (Presentation API) está sendo abandonado pelo próprio Chrome (ata do
  W3C de 30/Out/2026). Não construir em cima dele.

### 4.3 Sticks e caixas

| Aparelho | Preço visto (23/Dez/2026) | Serve? |
|---|---|---|
| **Xiaomi TV Stick 4K 2ª geração** | R$ 510 a 684 | **sim**: Google TV (Android 14), 2 GB, Wi-Fi 6, código Anatel no anúncio |
| Xiaomi TV Box S 3ª geração | R$ 845 a 900 | sim, mas há dúvida sobre homologação |
| Google TV Streamer 4K | R$ 730 a 900 (importado) | sim; não é vendido oficialmente no Brasil |
| Intelbras Izy Play Stick | R$ 250 a 380 | talvez: Android TV 11, aparelho fraco |
| Fire TV Stick 4K / 4K Max (Fire OS) | R$ 250 a 610 | segunda escolha: sem Google Cast, motor controlado pela Amazon |
| **Fire TV Stick HD 2ª ger. / 4K Select (Vega OS)** | R$ 250 a 420 | **não**: não instala app de fora e não tem navegador livre |
| Roku, Apple TV | — | não: sem navegador |

Não confirmamos em nenhum stick: versão exata do motor web, WebGL 2, WebRTC e leitura das setas do controle numa página.
É o primeiro teste a fazer se o dono comprar um. Ícone na tela inicial exige um aplicativo-casca pequeno (Android TV não
instala PWA).

**Google Cast** serve como botão "mandar o jogo para a TV" para quem tem Chromecast, Google TV ou LG/Samsung novas, mas não
como base: cadastro de US$ 5, imagem em 720p nos Chromecasts, a TV fecha o app parado depois de 5 minutos, e iPhone não
envia a partir de página. [fonte]

### 4.4 Aviso sobre a caixa BTV

- A Ancine entregou à Anatel uma lista de mais de 100 caixas piratas, nenhuma homologada, com a marca BTV entre elas. [2ª mão]
- A Anatel informou mais de 1,5 milhão de caixas não homologadas infectadas pelo BadBox 2.0 no Brasil e orienta desligar e
  trocar por modelo homologado. [2ª mão]
- Não achamos o modelo B13 citado nominalmente em lista de vírus.

Recomendação: tratar como aparelho não confiável. Não usar como tela dos jogos, não entrar em contas nele e pensar em
tirá-lo da rede da casa. Nunca indicar a clientes.

---

## 5. Rosto

### 5.1 Motor

**MediaPipe Face Landmarker** (Apache-2.0, arquivo de 3,76 MB): 478 pontos do rosto, 52 medidas de expressão e a posição
da cabeça em 3D. É a mesma biblioteca do corpo. O modelo não muda desde 2022/2023. [fonte]

Limites declarados pelo próprio Google [fonte, fichas dos modelos]:

- O detector de rosto perto é para até uns 2 m, e o rosto deve ocupar ao menos 20 % do lado da imagem.
- Não serve com o rosto virado mais de 80° ou menos da metade visível.
- Pouca luz, movimento e objetos na frente pioram e fazem tremer.
- **Não há avaliação com crianças, óculos ou máscara.**

Consequência [estimativa]: funciona na distância de selfie (celular ou tablet na mão). Com a criança a 2 ou 3 m, é preciso
recortar a imagem em volta da cabeça (usando o resultado do corpo) antes de rodar o rosto. Para achar rosto pequeno e
longe, a única opção de licença livre é o YuNet (MIT).

Velocidade: o único número de navegador em celular intermediário é um relato de 21/Nov/2026 num Redmi Note 11S: 7 leituras
por segundo com placa gráfica e 11,5 sem ela. [relato de terceiro] Não há número para o S24.

### 5.2 Expressões como controle de jogo

| Expressão | Como medir | Confiança |
|---|---|---|
| Boca aberta | `jawOpen`, ou abertura dos lábios ÷ largura | alta; usada pelo produto do Google [fonte + estimativa] |
| Sorriso | média de `mouthSmileLeft/Right` | média-alta |
| Piscar / piscadela | `eyeBlinkLeft/Right` | piscar média-alta; piscadela média (criança pequena tem dificuldade) |
| Sobrancelha levantada | `browInnerUp`, `browOuterUp` | média; franja e armação atrapalham |
| Bico de beijo | `mouthPucker`, `mouthFunnel` | média |
| Bochecha cheia | `cheekPuff` | **não usar**: o mantenedor diz que não funciona [fonte] |
| Língua de fora | não existe na saída | **indisponível** (pedido aberto em 19/Dez/2026) [fonte] |
| Inclinar, acenar, negar com a cabeça | ângulos tirados da matriz da cabeça | alta dentro dos limites |
| Olhar para os lados | `eyeLook*` ou pontos da íris | baixa-média: só "esquerda/direita" grosso |
| Está olhando para a tela? | rosto presente e cabeça a menos de ±20 a 25° | serve só para pausar o jogo; nunca guardar |

A coluna de confiança é em boa parte julgamento nosso: o Google publica só um erro médio agregado (0,199), não por expressão.

Regras práticas [estimativa]:

- Dois limites (liga por volta de 0,5 a 0,6; desliga por volta de 0,3 a 0,35) e um mínimo de 100 a 200 ms segurando.
- Calibrar cada criança em 2 ou 3 segundos, como brincadeira ("faz um bocão!").
- **"Esquerda" e "direita" são as do rosto da pessoa.** Espelhar a imagem troca os lados; o código tem de destrocar. [fonte]
- Entradas principais para 3 a 5 anos: boca aberta e inclinar a cabeça.
- Rodadas de rosto de 30 a 60 segundos (o rosto cansa). Sempre ter o toque como alternativa.

O Projeto Gameface do Google (Apache-2.0, arquivado em 05/Set/2025, só Windows e Android) usa 9 gestos de rosto com limite
de 0 a 1 e modo "tocar" ou "segurar". É simples de refazer em JavaScript. [fonte]

**Não adivinhar emoção.** A ciência contesta que expressão revele sentimento (Barrett e colegas, 2019 [2ª mão]), a União
Europeia proíbe inferir emoção em escola e trabalho (Regulamento de IA, art. 5(1)(f) [fonte]), e o ECA Digital proíbe
análise emocional para dirigir publicidade a menores (art. 22 [fonte]). O jogo diz "sorrisão detectado", nunca "a criança
está feliz", e não guarda nada.

### 5.3 Maquiagem e cabelo (Purpurina, Peluqueria)

- Batom, sombra, blush e delineador: preencher polígonos formados por pontos fixos do rosto, borrar a borda e misturar com
  a pele por baixo. Pintura de rosto e máscara: textura esticada sobre a malha de 478 pontos. Tiara e óculos: presos à
  posição 3D da cabeça. [estimativa: prática comum; a matriz está na documentação]
- Cor de cabelo: modelo **HairSegmenter** do MediaPipe, 782 KB, Apache-2.0, cerca de 52 a 58 ms num Pixel 6, melhor em
  selfie de perto (menos de 1,5 m); falha em fios finos, tranças e cabelo coberto. [fonte]
- O modelo que separa pele, cabelo e roupa de uma vez tem 16 MB e é pesado para celular intermediário. [fonte]

| Caminho | Licença e preço | Roda só no aparelho? | Serve? |
|---|---|---|---|
| **Código próprio sobre o MediaPipe** | Apache-2.0, grátis | sim | **melhor opção** |
| MindAR | MIT, grátis | sim | bom para enfeites 3D; um mantenedor só |
| Jeeliz FaceFilter | Apache-2.0, grátis | sim | alternativa leve, sem malha densa |
| 8th Wall | plataforma encerrada; núcleo e efeitos de rosto abertos (MIT) | sim | usável; futuro depende da comunidade |
| Snap Camera Kit | grátis, exige conteúdo 13+ | não | **não** para app infantil |
| DeepAR, Banuba | pagos por usuário ativo | proprietário | não |

### 5.4 Reconhecer quem é (identidade): não fazer

- **Erra mais em criança.** Relatório do NIST (2019) e estudos acadêmicos apontam erro bem maior em crianças; irmãos são o
  pior caso e o rosto muda em meses. [2ª mão]
- **Quase não há modelo de licença livre.** Só o SFace (Apache-2.0); os da InsightFace são só para pesquisa. [fonte]
- **Lei.** Dado biométrico ligado a uma pessoa é dado sensível (LGPD, art. 5º II); criança exige consentimento específico
  de um responsável e o jogo não pode condicionar a participação a dado desnecessário (art. 14). [fonte]
- A ANPD não tem norma final sobre biometria. A decisão recente que existe sobre rosto de criança é uma **suspensão**: o
  reconhecimento facial para chamada nas escolas do Paraná (Despacho 2/2026/SFI, publicado em 06/Ago/2026). [fonte]
- Não está decidido se um "molde do rosto" guardado só no aparelho faz da empresa responsável por dado sensível. [incerto]

O ganho seria pular um toque. Alternativas: escolher avatar ou bichinho com botão grande; lembrar o último perfil. As
fichas do Google dizem que pontos e expressões não identificam ninguém nem guardam representação única do rosto. [fonte]

Estimar idade pelo rosto também não é necessário: o guia final da ANPD (09/Dez/2026) é por risco, e serviço de baixo risco
não precisa checar idade. Vale a partir de 18/Mar/2027. [fonte]

---

## 6. Braços, corpo e gestos

### 6.1 Régua comum

Toda distância é dividida pelo **comprimento do tronco** (meio dos ombros até meio dos quadris, suavizado em 1 s). É
melhor que a largura dos ombros, que some quando o corpo vira de lado. Abaixo, "T" é essa régua.

### 6.2 Andar e correr no lugar

A pesquisa de realidade virtual tem dois métodos clássicos [fonte]:

- **LLCM-WIP** (2008): a velocidade vem direto da velocidade vertical do calcanhar. Começa e para rápido.
- **GUD WIP** (2010): máquina de estados por pé (no chão, subindo, descendo). O pé "saiu" quando sobe mais de 2 cm **e**
  a mais de 0,5 m/s; a velocidade vem do ritmo dos passos; para quando o ritmo cai abaixo de 0,8 passo por segundo, cerca
  de 500 ms depois do último passo. Estudado de 1,0 a 2,5 passos por segundo.

Para os jogos [estimativa]: juntar os dois. Começar pela energia das pernas (resposta em 150 a 250 ms) e manter pelo ritmo
(que dá a velocidade e separa andar de correr). Exigir pernas alternadas, para um chute não contar como passo. Se os pés
não aparecem, cair para a subida do joelho; se nem isso, para o balanço dos braços.

### 6.3 Tabela de movimentos

Todos os números são **ponto de partida não testado**. Atraso supondo 30 leituras por segundo.

| Movimento | O que medir | Regra de partida | Onde erra | Atraso |
|---|---|---|---|---|
| Andar / correr no lugar | subida do tornozelo, ritmo | ver 6.2 | pés fora do quadro; pequenos pulam sem alternar | 150 a 250 ms |
| Passo de lado (posição) | centro do quadril ÷ largura calibrada | entra em 0,6; sai em 0,4 | criança vai chegando perto da câmera | 100 ms |
| Inclinar o corpo | ângulo ombros-quadril com a vertical | entra em 12°; sai em 7° | passo de lado confundido com inclinação | 100 a 150 ms |
| Pular | quadril subindo rápido **e** os dois tornozelos fora do chão | mais de 1,2 T/s e 0,05 T | ponta dos pés; andar para a câmera; borrão | 70 a 130 ms |
| Agachar | altura (ombro ao tornozelo) ÷ altura em pé | abaixo de 0,75 | de frente o ângulo do joelho engana | 150 ms |
| Braços para cima | punho 0,5 T acima do ombro por 150 ms | sai quando o punho desce | mão sai pelo topo do quadro | 150 a 200 ms |
| Pose em T | cotovelos acima de 150°, punhos na altura dos ombros | segurar 300 ms | em pé (retrato) as mãos são cortadas | 300 ms |
| Palma | distância entre punhos ÷ T | abaixo de 0,25 chegando rápido; descanso de 250 ms | palma rápida a 15 leituras/s escapa | 50 a 100 ms |
| Soco | cotovelo abre de menos de 100° para mais de 150° em 200 ms | — | soco na direção da câmera quase não aparece | 100 a 150 ms |
| Chute | tornozelo rápido e alto, joelho esticado | — | confunde com passo | 100 a 150 ms |
| Acenar | punho acima do cotovelo, 3 idas e voltas em 1,2 s | — | coçar a cabeça | 0,6 a 1 s |
| Bater asas | os dois punhos sobem e descem juntos, 2 ciclos | — | — | 0,7 s |
| Girar | largura dos ombros encolhe, inverte e volta | em até 3 s | o modelo troca esquerda e direita de costas | no fim do giro |
| Estátua | energia de movimento baixa por 400 ms | "mexeu" acima de 0,5 T/s por 100 ms | tremor do modelo em pouca luz | 400 ms / 100 ms |
| Mão na cabeça, joelho, pé | menor distância do punho ao alvo | abaixo de 0,3 a 0,35 T por 250 ms | no pé o tronco dobra e os pontos pioram | 250 a 350 ms |

**Plano B quando os pontos estão ruins** [estimativa]: se menos de 8 dos 12 pontos do corpo estão confiáveis por meio
segundo, o motor passa para o "modo energia" (diferença entre quadros numa imagem pequena) e avisa o jogo
(`qualidade: 'energia'`). Importa para criança pequena, muito perto, cortada ou duas sobrepostas.

Por que isso importa: os modelos foram treinados quase só com adultos. Estudos com bebês mostram o MediaPipe como o mais
rápido, mas não o mais preciso, e às vezes grudando no adulto da cena. [fonte] Não achamos estudo com crianças de 3 a 10
anos em distância de brincadeira.

### 6.4 Gestos para mexer no menu da TV

O que a literatura diz:

- **Toque de Midas** (acionar sem querer): um estudo da Microsoft (CHI 2014) mediu a intenção de interagir por postura
  (peso 0,67), mão acima da cintura (0,15), olhar para a tela (0,12), acenar (0,11). A postura disse mais que o olhar.
  Combinada com "levantar a mão aberta", superou o "acene para começar" do Xbox em 12 % de acerto e 20 % de tempo. [fonte]
- **Modelo do Kinect**: uma zona de interação na frente do corpo, um usuário principal e uma mão principal, "apertar"
  empurrando a mão, "agarrar" fechando o punho, e um espelhinho mostrando o que o sensor vê. [fonte: documentação Microsoft]
- **Cansaço** ("braço de gorila"): gasta menos com o braço dobrado, entre o ombro e a cintura. [fonte: Hincapié-Ramos, CHI 2014]
- **Apontar de longe** como um laser é impreciso por causa do tremor da mão. [2ª mão]
- Samsung e LG tiveram TV com câmera e gestos (2013) e abandonaram. [fonte]

Conjunto mínimo recomendado [estimativa, apoiada nas fontes acima]:

1. **Começar:** mão aberta levantada (acima do cotovelo e da cintura), corpo de frente, por 400 ms. Nunca só um aceno.
2. **Terminar:** mão abaixo do quadril por 600 ms, ou a pessoa se vira ou sai.
3. **Navegar por foco, sem cursor livre:** grade de no máximo 6 blocos grandes. Próximo/anterior com um deslize da mão; para
   os menores, inclinar o corpo ou dar um passo de lado.
4. **Escolher:** ficar parado 0,8 a 1 s sobre o bloco, com um anel enchendo. Alternativa: as duas mãos para cima.
5. **Voltar:** um bloco "voltar" sempre presente.
6. **Pausar:** pose em T ou antebraços cruzados por 1 s. Não usar "mão para cima": bate com o começar.
7. **Sempre mostrar:** o espelhinho ou a silhueta, o estado da mão e o progresso de cada espera.
8. **Sem braço acima do ombro por mais de alguns segundos.** Menu resolvido em menos de 20 s.

### 6.5 Mãos a 2 ou 3 metros

- O modo "holístico" do Google já faz o que precisamos: acha o punho pelo corpo, recorta a região da mão na imagem grande e
  roda o modelo de mão no recorte. [fonte: blog de pesquisa do Google, 2020]
- Conta nossa: a 2,5 m, a mão de um adulto tem cerca de 69 pontos de largura numa imagem de 1280; a de uma criança, 46.
  Depois da redução interna do detector sobram uns 10 pontos. Por isso falha. [estimativa]
- Recomendação: não rodar o modelo de mão na imagem inteira. Só para a mão "engajada", recortar em volta do punho, a 10 a
  15 vezes por segundo, e só enquanto houver mão engajada. Custo no celular: ninguém mediu; testar.

### 6.6 Aprender movimentos (ensinar gesto)

- Molde que funcionou numa competição do Google (2023): rede pequena de convoluções no tempo sobre os pontos. [2ª mão]
- Desenho sugerido [estimativa]: janela de 1 a 1,5 s, passo de 100 a 150 ms, sempre uma classe "nenhum", recusar quando a
  certeza for menor que 0,7, exigir 2 janelas seguidas. Para "ensine seu gesto": vizinhos mais próximos ou moldes com
  alinhamento no tempo, sem rede nenhuma.
- Rodar modelos pequenos: LiteRT.js (lançado em 09/Jul/2026, roda arquivos `.tflite`) ou ONNX Runtime Web (MIT). O
  TensorFlow entrou em modo de manutenção em dezembro/2026. [fonte / 2ª mão]

### 6.7 Contar repetições sem regra por exercício

Contador genérico [estimativa, apoiada em artigo de 2025 e relatos]: guardar 6 s de pontos, achar a direção em que o corpo
mais varia, olhar se o sinal se repete (autocorrelação acima de 0,5 com período entre 0,4 e 4 s) e contar um ciclo completo
por repetição.

Armadilhas conhecidas: o sinal inverte de sinal entre janelas; trocar de exercício gera contagem falsa.
**Atenção:** existem patentes americanas (US9174084B2 e US20220138966A1) descrevendo esse mesmo tipo de método. Conferir
antes de pôr num produto comercial.

### 6.8 Corrigir postura: o que dá para afirmar

- Erro típico do MediaPipe com uma câmera: 6 a 15 graus. Agachamento: 8,8° de erro médio contra medida de referência.
  Ângulos fora do plano da câmera erram muito. [2ª mão / fonte]
- Dá para defender: profundidade do agachamento em 3 faixas, amplitude de joelho e cotovelo, ritmo, tronco muito inclinado
  (vista de lado); simetria e largura dos pés (vista de frente).
- Não fazer: joelho para dentro em graus, coluna arredondada, quadril caído na prancha visto de frente, risco de lesão.
- Pedir a vista certa por exercício e conferir. Palavras: "parece", "tente descer um pouco mais", "estimativa". Nunca
  "postura correta", "seguro" ou diagnóstico. Avisar: não é equipamento médico; pare se sentir dor.

### 6.9 Sala pequena: a que distância ficar

Conta nossa com lente ideal [estimativa]. Distância mínima em metros para caber o corpo inteiro:

| Câmera e posição do celular | Criança 1,10 m em pé | Criança, braços para cima | Adulto 1,75 m em pé | Adulto, braços para cima |
|---|---|---|---|---|
| Principal, em pé (retrato) | 0,90 | 1,07 | 1,43 | 1,69 |
| Principal, deitado, imagem 4:3 | 1,20 | 1,42 | 1,91 | 2,26 |
| Principal, deitado, imagem 16:9 | 1,60 | 1,89 | 2,55 | 3,01 |
| Grande-angular, em pé | 0,44 | 0,52 | 0,69 | 0,82 |
| Grande-angular, deitado 4:3 | 0,58 | 0,69 | 0,93 | 1,09 |
| Grande-angular, deitado 16:9 | 0,78 | 0,92 | 1,23 | 1,46 |

Leituras:

- **Em pé (retrato) é para um jogador**: cabe um adulto a 1,7 m, mas a cena tem só 1,28 m de largura. Dois jogadores ou
  passo de lado pedem o celular deitado.
- **Pedir imagem 4:3 em vez de 16:9** ganha quase 1 metro de sala com o celular deitado.
- Celular reto numa prateleira a 1 m de altura só enxerga o chão a partir de 2,65 m. Inclinar para baixo ou baixar.
- No S24, a câmera da frente (cerca de 80°) não é mais aberta que a principal (cerca de 85°). Só a grande-angular (120°) ajuda. [2ª mão]

### 6.10 Dança

- **Batida:** não detectar ao vivo. Para as faixas do jogo, calcular antes e guardar a grade de batidas. Descontar o atraso
  de som da TV (50 a 200 ms) com uma calibração. Janela de ±¼ de batida por passo. [estimativa]
- **Ficar parado não pontua:** exigir pelo menos 40 % da energia de movimento da coreografia. [estimativa]
- **Coreografia tem direito autoral no Brasil** (Lei 9.610/98, art. 7º, IV). Copiar a de um clipe ou de um jogo comercial
  exige autorização; criar ou encomendar as nossas, com cessão por escrito. [fonte]
- **Música:** as regras do Spotify proíbem sincronizar com imagem e fazer jogo; as do YouTube proíbem separar o áudio.
  Usar faixas livres ou encomendadas. Pedir opinião de advogado antes de qualquer lançamento comercial com música. [fonte]
- A biblioteca Essentia.js é AGPL: não usar. [fonte]

---

## 7. Desempenho e câmera

### 7.1 A biblioteca andou: 0.10.14 → 1.5.0

Os apps de hoje usam a 0.10.14 (2024). A atual é a **1.5.0** (18/Dez/2026; conferimos baixando o pacote). O que muda [fonte]:

1. **A 1.5.0 busca os arquivos num servidor do Google se não dissermos onde estão.** Passar sempre o caminho da nossa cópia
   (`1.0/libs/`), senão quebra a regra "nada de fora".
2. **Desde a 1.2.2 exige WebAssembly SIMD.** Celulares atuais têm; a TV de 2021 não (e não precisa).
3. Três versões mexeram no funcionamento "em segundo plano" (worker). O defeito que anotamos em novembro precisa ser retestado.
4. A 1.0.0 fala em "estrutura de registro" e "aviso de privacidade". **Ler o que isso faz antes de adotar**, porque o motor
   promete que nada sai do aparelho. Não conseguimos confirmar.
5. Correção de coordenadas em imagem não quadrada (0.10.15): os pontos podem mudar um pouco.
6. **Nenhum modelo novo** de corpo, mão ou rosto. Os arquivos são os mesmos desde 2023.

### 7.2 Velocidade: o que existe e o que estimamos

Dados reais continuam raros. O único de 2026 em celular intermediário (modelo de rosto, Redmi Note 11S): **com placa
gráfica 7 leituras/s; sem ela 11,5**; num arranjo próprio com LiteRT.js, 16 a 17. [relato de terceiro, bem instrumentado]

Estimativas nossas, de baixa confiança (corpo, modelo leve / completo, leituras por segundo):

| Classe de celular | Com placa gráfica | Só processador |
|---|---|---|
| Galaxy S24 | 30 / 25 a 30 | 20 a 35 / 12 a 25 |
| Galaxy A25, A35, A55 e parecidos | 15 a 30 / 10 a 22 | 10 a 20 / 6 a 12 |
| Moto G, Galaxy A15 e parecidos | 6 a 15 / 4 a 10 | 6 a 12 / 3 a 7 |
| iPhone 12 e 13 | 25 a 30 / 20 a 30 | 15 a 30 / 10 a 20 |

Consequências para o motor:

- **Medir os dois modos por 2 s ao abrir e ficar com o mais rápido.** "Placa gráfica" não é padrão seguro em celular intermediário.
- Imagem de 480p a 720p basta (o modelo enxerga 224 e 256 pontos de lado).
- Não existe no celular uma função que avise aquecimento. Vigiar a média do tempo de leitura e descer um degrau (completo →
  leve, 30 → 15 por segundo com interpolação) quando piorar.
- Não achamos modelo claramente melhor que o atual para navegador de celular. Os fortes (RTMPose, RTMW) são Apache-2.0, mas
  sem número em navegador; o YOLO continua fora por licença (AGPL).

### 7.3 Câmera grande-angular pelo navegador

- **iPhone:** o Safari lista as lentes pelo nome ("Back Ultra Wide Camera"). Num iPhone 17, a câmera da frente padrão já é
  a grande-angular. Evitar as câmeras "Dual/Triple", que trocam de lente sozinhas. [relato de terceiro, Dez/2026]
- **Pixel:** o zoom mínimo é menor que 1, e reduzir o zoom chega à grande-angular. [relato de terceiro]
- **Samsung:** num Galaxy S21 (teste em app nativo), o zoom começa em 1 e a grande-angular é outra câmera. **Não achamos
  ninguém confirmando o que o S24 mostra para uma página.** É o primeiro item da fase 0.
- A permissão de câmera em app instalado no iPhone continua pedindo de novo a cada abertura (defeito ainda aberto no WebKit). [fonte]

Ordem de escolha da lente [estimativa]: abrir a câmera do lado pedido; se o zoom mínimo for menor que 1, usar o mínimo;
senão procurar outra câmera com nome de grande-angular; senão testar as demais câmeras traseiras e ficar com a mais aberta
(ou deixar a pessoa escolher por miniatura, uma vez); guardar a escolha; na falta, câmera principal com o celular deitado.

### 7.4 E um aplicativo nativo?

- Empacotar o site como app Android (TWA) roda no mesmo Chrome: **dá loja, não dá velocidade**. [fonte]
- As regras do Google Play para famílias dizem que o app "não pode ser só uma janela para um site" e tratam câmera de
  criança como dado sensível. [fonte] Risco para um app-casca.
- Nativo de verdade seria provavelmente 2 vezes mais rápido em celular intermediário [estimativa], ao custo de manter lojas.
  Só considerar se as medições da fase 0 forem ruins.

---

## 8. Onde um modelo de IA mais forte ajuda

### 8.1 O que os testes de 2026 mostram

| Tarefa | Resultado | Fonte |
|---|---|---|
| Contar flexões em vídeo | melhor modelo: 42,1 % de acerto exato; outros dois grandes: 10,9 % e 9,5 %; "responder sempre 10" faz 9,9 % | PushupBench, 25/Abr/2026 |
| Julgar postura em vídeo | "só um pouco acima do acaso"; tendência a dizer "está correto" | arXiv 2604.08294, 09/Abr/2026 |
| Achar erro de execução | o melhor chega a 72 de 100 (o acaso dá 54); recebendo a percepção certa, a lembrança sobe de 48 % para 90 % | FitAQA, 08/Dez/2026 |

A última linha é a chave: **o gargalo é enxergar, não raciocinar.** Se o celular mede e entrega os números, o modelo
escreve bem.

### 8.2 O desenho que vale a pena

1. O motor, no celular, mede e decide tudo por regra fixa. Monta um resumo pequeno da série (repetições, ritmo, amplitude,
   assimetria, achados por código, confiança).
2. Só com internet e com a pessoa aceitando, o resumo (só números) vai ao porteiro de IA da plataforma, que devolve 2 ou 3
   frases em PT, EN ou ES.
3. As frases ficam guardadas por combinação (exercício, achados, idioma, faixa de idade). Um conjunto revisado por gente
   já vai dentro do app, para funcionar sem internet.
4. **Para criança: só frases prontas e revisadas. Nenhuma geração ao vivo.**

Custo [estimativa]: cerca de US$ 0,0005 por série, antes do reaproveitamento. Nenhuma imagem sai do aparelho.

### 8.3 Usar e não usar

| Usar | Não usar |
|---|---|
| Montar regras, dicas e traduções na oficina | Julgar cada quadro ou repetição ao vivo (custo, atraso) |
| Escrever a frase a partir de números | Mandar imagem de criança para qualquer nuvem |
| Analisar gravações de teste do próprio dono (adulto) | Promessa médica ou de fisioterapia |
| Frases revisadas e guardadas para crianças | Texto gerado na hora para criança |
| Escrever testes e revisar limites a partir de dados | Modelo como verdade para contagem ou postura |

**Bloqueio prático:** os termos da API do Gemini proíbem uso em serviço dirigido a menores de 18 ou provavelmente acessado
por eles, e a faixa grátis usa os dados para melhorar produtos (termos de 23/Mar/2026). [fonte] Nos jogos infantis, nenhuma
chamada a esse provedor.

### 8.4 Como a IA que programa trabalha melhor neste tipo de código

É o remédio para o "vibe code" que o dono quer evitar. Receita:

1. Gravar clipes de pontos (só números) com o resultado esperado: repetições, eventos com hora, achados.
2. Um reprodutor em Node passa o clipe quadro a quadro com relógio falso. Sem navegador, sem modelo, sempre igual.
3. Arquivos de resultado de referência; diferença é revisada, nunca aceita automático.
4. Testes de propriedade dos filtros: parado entra, parado sai; atraso limitado; espelhar não muda o resultado.
5. Critério em número no pedido: "contagem exata em 20 clipes limpos, ±1 em 10 ruidosos; nenhuma repetição falsa no clipe parado".
6. Um teste de navegador com câmera falsa: `--use-fake-device-for-media-stream`,
   `--use-file-for-fake-video-capture=arquivo.y4m` (ou `.mjpeg`) e `--use-fake-ui-for-media-stream`. [fonte: documentação do Chromium/WebRTC]
7. **Gerador de pontos sintéticos**: curvas de ângulo → boneco de palito → câmera virtual → ruído, sumiços, troca de lados.
   Sem problema de licença e com gabarito exato.
8. Teste vermelho antes do código, em commit separado (regra da plataforma).

Dados prontos: quase todos são só para pesquisa (AMASS, FLAG3D, vídeos do AIST) ou proíbem treinar IA (Mixamo, Pixabay,
Pexels). Livres de fato: Free Exercise DB (domínio público, só os textos), CMU mocap, InfiniteRep (CC BY 4.0, conferir o
arquivo de licença).

### 8.5 IA dentro do celular

Ainda não. A IA embutida do Chrome é só para computador e não tem português (página atualizada em 21/Out/2026). [fonte]
A única peça que vale um experimento pequeno é a API de tradução no Android.

---

## 9. Mercado, desenho para crianças e lei

### 9.1 O que existe

| Produto | Fato | Lição |
|---|---|---|
| **Nex Playground** (cubo com câmera no HDMI) | 600 mil unidades em 2025; a retenção foi 10 vezes melhor na TV que no celular; "nenhum vídeo ou áudio é guardado" [fonte] | vende confiança dos pais e brincadeira sem atrito; confirma a TV como tela |
| **Just Dance 2026** | câmera do celular lê a pose, **um jogador só**, com passo de encaixar na silhueta [fonte] | até a Ubisoft limita o modo câmera |
| Just Dance Now na LG | webOS 22 em diante; o controle é o movimento do controle remoto ou do celular, sem câmera [2ª mão] | modelo "TV mostra, celular controla" |
| Kinect | 10 falhas listadas em 2014: espaço, luz, bicho e brinquedo lidos como gente, poucos jogos [fonte] | o que evitar |
| Happy Action Theater | feito para criança de 2 anos brincar sozinha: sem meta, sem derrota, sem gesto exigido [2ª mão] | o que copiar |
| Peloton Guide, Mirror, Plaicise | encerrados | aparelho de câmera para exercício não se sustentou |
| Ready Player Me (avatares) | comprado pela Netflix; serviço encerrando | não depender de serviço de avatar; ter os personagens em arquivo próprio |

**Nenhum produto conhecido de brincadeira com câmera para criança roda no navegador.** É um espaço vazio.

**Comprar pronto não compensa.** Os kits comerciais são para app nativo, cobram por aparelho ativo e vendem biblioteca de
exercício de adulto. O MediaPipe (grátis) continua sendo a base.

Código aberto útil: Kalidokit (MIT; a matemática para um personagem imitar o corpo; abandonado, então portar e não
depender), three-vrm (MIT), Trystero (MIT; salas sem servidor).

### 9.2 Desenho para crianças

Achados [fonte]:

- Crianças de 5 a 9 anos mexem mais rápido, mais exagerado, menos suave e **não repetem igual**; ocupam mais espaço e mexem
  os braços para equilibrar as pernas. Recomendação dos autores: movimento simples de um membro, reconhecimento folgado,
  olhar só as juntas que importam. (Aloba e Anthony, 2021)
- Teste do Kinect Vila Sésamo: a criança não sabia que movimento fazer; gesto pequeno não era visto; sem retorno imediato,
  desistia; criança de 3 anos não navega menu; trechos de cerca de 7 minutos.

| Item | 3 a 5 anos | 6 a 8 anos | 9 a 10 anos |
|---|---|---|---|
| Começar | sem leitura; personagem mostra e fala; o adulto arruma o celular | igual, com ícones | texto curto |
| Gestos | grandes: acenar, alcançar, pular com os dois pés. Sem equilíbrio num pé, sem esquerda/direita | passo de lado, agachar, sequências simples | ritmo da música, alternar membros |
| Reconhecer | premiar qualquer movimento; zonas, não poses | pose folgada | tempo mais apertado como nível opcional |
| Tolerância | segundos | janela larga | mais estreita, nunca de adulto |
| Errar | não existe | sem "fim de jogo" | erro leve, tenta de novo na hora |
| Corpo sumiu | pausa sem punição; o personagem procura a criança | igual | igual, com dica de enquadramento |
| Sessão | cenas de 5 a 7 minutos | 10 a 15 minutos | 15 a 20, com convite a pausar |
| Irmãos | todo mundo que aparece mexe na cena | cooperar primeiro | por vez ou cada um no seu lado |

A tabela é síntese nossa. O Google Play exige, em experiência de realidade aumentada para criança, um aviso ao abrir sobre
supervisão de adulto e espaço ao redor. [fonte]

### 9.3 Lei e privacidade (não é aconselhamento jurídico)

**ECA Digital (Lei 15.211/2025)** [fonte, salvo marca]:

- Em vigor desde 17/Mar/2026; regulamentado pelo Decreto 12.880/2026; quem fiscaliza é a ANPD.
- Vale para serviço dirigido a criança ou de "acesso provável". **O Decreto presume acesso provável para jogos.** [2ª mão]
- Privacidade no nível mais protetor por padrão (art. 7º). Proibido perfilar para anúncio e usar análise emocional ou
  realidade aumentada para isso (arts. 22 e 26). Proibida caixa de recompensa (art. 20).
- Guia final da ANPD sobre checagem de idade em 09/Dez/2026; fiscalização a partir de 18/Mar/2027.
- Multa de até 10 % do faturamento no Brasil, com teto de R$ 50 milhões por infração.
- A lei não trata de câmera ou biometria em si.

**Não confirmado:** o que um jogo infantil pequeno e sem cadastro precisa fazer sobre checagem de idade. O guia de escopo
da ANPD ainda não saiu.

**Lista para qualquer recurso de câmera em app infantil:**

1. Tudo processado na memória do aparelho. Não enviar, guardar ou registrar imagem, pontos ou expressões.
2. Nenhum molde de rosto; nenhuma inferência de identidade, idade, gênero ou emoção.
3. Arquivos da biblioteca e dos modelos na nossa hospedagem.
4. Câmera desligada por padrão; um adulto liga; indicador visível e desligar com um toque.
5. Aviso aos pais em linguagem simples, com versão para a criança.
6. Todo jogo funciona por toque. A câmera nunca é condição para brincar (LGPD, art. 14, § 4º).
7. Sinais do rosto ou do corpo nunca usados para anúncio ou perfil.
8. Uma nota curta registrando essas escolhas.

Texto sugerido para os pais (só vale se cada parte for verdade, inclusive sem medição de terceiros):

> A câmera é usada só para ver os movimentos e fazer o jogo funcionar. A imagem é processada neste aparelho, não é gravada
> e não é enviada para a internet nem para nós. Não há anúncios, cadastro, chat ou compras. Um adulto deve preparar o
> espaço e acompanhar a brincadeira.

### 9.4 O que se pode dizer sobre saúde

- Estudos: efeito pequeno de jogos de movimento nas habilidades motoras (3 a 12 anos, 2022); em 2026, "tão eficazes quanto
  atividade tradicional", dependendo de orientação. Num deles a brincadeira tradicional gastou mais energia. [2ª mão]
- Sociedade Brasileira de Pediatria (atualização de 2024): sem telas antes dos 2 anos; até 1 h por dia de 2 a 5; 1 a 2 h de
  6 a 10; sempre com supervisão. [fonte]
- **Pode dizer:** "brincadeira ativa em frente à tela", "feito para mexer o corpo", "sessões curtas, com um adulto por perto".
- **Não pode dizer:** que desenvolve habilidade motora, que substitui brincar lá fora ou educação física, que trata algo,
  ou que não conta como tempo de tela. Nada para menores de 2 anos.

### 9.5 Brasil em números

- Internet em 95 % das casas (2025). 53,5 % dos usuários entraram na internet pela TV em 2024, a primeira vez acima da metade. [2ª mão, IBGE]
- Crianças de 9 e 10 anos com celular próprio caíram de 67 % para 55 % em um ano: dependem do celular dos pais ou da TV. [2ª mão, TIC Kids Online 2025]
- Celulares abaixo de R$ 1.200 foram 40 % das vendas em 2025: desenhar para Android simples. [2ª mão]
- América Latina: Samsung e LG têm 51 % do mercado de TVs; Tizen, Android e webOS somam 72 % das TVs em uso. Não achamos
  número só do Brasil. [2ª mão]

---

## 10. O que muda no plano do motor

Nada da arquitetura aprovada em 19/Nov/2026 cai. Acréscimos propostos (**nenhum está aprovado; são para o dono decidir**):

| Proposta | Por quê |
|---|---|
| A fase 0 fica mais curta e mais certeira (lista abaixo) | o laboratório já respondeu parte das 12 perguntas |
| Regra nova: o lado da TV passa por um teste automático no Chromium 79 | uma `?.` de terceiros derruba tudo (seção 2.2) |
| Na TV, não carregar a biblioteca do Supabase atual | é a causa certa de falha de hoje |
| Retransmissor próprio (Cloudflare) como cano de reserva, no plano grátis | 18 h de sala por dia de graça; fecha a dúvida da pendência 8 |
| Módulo `rosto` (expressões e cabeça) e módulo de maquiagem sobre ele | pedido do dono; mesma biblioteca |
| "Modo energia" quando os pontos estão ruins | criança pequena, cortada ou muito perto |
| Biblioteca de movimentos de jogo (seção 6.3) dentro de `contagem`/`medidas` | é o que falta entre os pontos e o jogo |
| Escolha automática do modo mais rápido ao abrir | placa gráfica pode perder em celular intermediário |
| Gerador de pontos sintéticos e reprodutor em Node, antes de qualquer lógica | permite testar sem celular e sem filmar ninguém |
| Não fazer identidade por rosto, idade por rosto nem emoção | seção 5.4 |

### Fase 0 revista: o que só a TV e o celular de verdade respondem

Na TV LG (abrindo uma página ou a casca):

1. `RTCPeerConnection` existe? No navegador e na casca?
2. Canal só de dados abre a partir de `solverone.com.br`, sem pedir permissão? Com rede local, com STUN e com TURN?
3. A TV confia no certificado do retransmissor (`wss://`)?
4. Atraso real: 1.000 pacotes a 30 por segundo em cada cano, mediana e 95 %; repetir com o celular no 4G.
5. Quadros por segundo desenhando em canvas e em WebGL.

No Galaxy S24 (Chrome e Samsung Internet):

6. Lista de câmeras e o zoom mínimo de cada uma: a grande-angular aparece?
7. Leituras por segundo do corpo: leve e completo, com e sem placa gráfica, 480p e 720p, versões 0.10.14 e 1.5.0.
8. O mesmo por 20 minutos, anotando a queda por calor.
9. Rodar em segundo plano (worker) na 1.5.0 funciona?
10. A criança e um adulto a 1,5; 2,5 e 3,5 m, em pé e sentados no chão, com luz normal e fraca.

Se o dono comprar um stick: versão do navegador, WebGL 2, WebRTC e leitura das setas do controle.

---

## 11. O que não foi confirmado

- Qualquer coisa na TV e no celular reais (seção 10).
- WebGPU no S24 (fontes se contradizem); o que a "estrutura de registro" da biblioteca 1.0.0 faz; licença e tamanho do LiteRT.js.
- Medição recente de atraso de espelhamento; atraso do AirPlay 2 numa LG; se o One UI 7/8 mudou o Smart View.
- Preço atual na Amazon; homologação da Xiaomi TV Box S 3ª geração; o modelo exato BTV B13 nas listas da Anatel.
- Texto das diretrizes do Kinect (arquivo não abriu); números próprios do LLCM-WIP.
- Precisão do modelo de corpo em crianças de 3 a 10 anos; confiança de cada expressão do rosto.
- Licenças de várias bases de dados e de bibliotecas de batida; situação das duas patentes de contagem.
- Obrigações de checagem de idade para jogo infantil pequeno sem cadastro; se molde de rosto só no aparelho é dado sensível
  da empresa.
- Parcela de TVs por sistema só no Brasil.
- Tudo o que está marcado [2ª mão] deve ser reaberto na fonte antes de ser citado em público.

---

## 12. Principais fontes

TV e transporte

- LG, motor web por versão: https://webostv.developer.lge.com/develop/specifications/web-api-and-web-engine
- LG, fórum, WebRTC: https://forum.webostv.developer.lge.com/t/inquiry-regarding-webrtc-support-on-webos-tv/28059 e
  https://forum.webostv.developer.lge.com/t/webrtc-support-in-webos-tv/2306
- App de chamada numa 50UP7750PSB: https://github.com/sergiomolina-fotografia/Videollamada-LG-app
- Protocolo SSAP (biblioteca lgtv2): https://github.com/hobbyquaker/lgtv2
- Samsung, motor web por ano: https://developer.samsung.com/smarttv/develop/specifications/web-engine-specifications.html
- Cloudflare Durable Objects, preços: https://developers.cloudflare.com/durable-objects/platform/pricing/
- Cloudflare TURN: https://developers.cloudflare.com/realtime/turn/
- Supabase Realtime, limites: https://supabase.com/docs/guides/realtime/limits
- Trava de rede local do Chrome: https://developer.chrome.com/blog/local-network-access
- OWASP, WebSocket: https://cheatsheetseries.owasp.org/cheatsheets/WebSocket_Security_Cheat_Sheet.html
- Jogos da Netflix na TV: https://help.netflix.com/en/node/602905750076006

Espelhamento e aparelhos

- Hsu et al., 2015: https://people.cs.nycu.edu.tw/~chuang/pubs/pdf/2016tomm.pdf
- Wi-Fi Alliance, Miracast: https://www.wi-fi.org/system/files/Wi-Fi_CERTIFIED_Miracast_Technical_Overview_20220201.pdf
- Samsung, adaptador USB-C para HDMI: https://www.samsung.com/ph/support/mobile-devices/how-to-use-a-samsung-usb-c-to-hdmi-adapter/
- Xiaomi TV Stick 4K 2ª geração (anúncio): https://www.kabum.com.br/produto/1032681/
- Amazon Vega OS: https://developer.amazon.com/docs/vega/0.24/overview-of-webview.html
- Google Cast: https://developers.google.com/cast/docs/registration e https://developers.google.com/cast/docs/web_sender
- W3C, ata de 30/Out/2026: https://www.w3.org/2026/10/30-webscreens-minutes.html
- Anatel e BadBox 2.0: https://teletime.com.br/12/08/2025/anatel-alerta-bad-box-2-0-infecta-15-milhao-de-tv-boxes-no-brasil/

Rosto

- Face Landmarker: https://developers.google.com/edge/mediapipe/solutions/vision/face_landmarker
- Fichas dos modelos: https://storage.googleapis.com/mediapipe-assets/Model%20Card%20MediaPipe%20Face%20Mesh%20V2.pdf e
  https://storage.googleapis.com/mediapipe-assets/Model%20Card%20Blendshape%20V2.pdf
- Língua e bochecha: https://github.com/google-ai-edge/mediapipe/issues/4403 e /issues/6443
- Projeto Gameface: https://github.com/google/project-gameface
- Segmentador de cabelo: https://huggingface.co/litert-community/MediaPipe-ImageSegmenter-Hair
- LGPD: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm
- ECA Digital: https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15211.htm
- ANPD, ECA Digital e guia de idade: https://www.gov.br/anpd/pt-br/assuntos/eca-digital
- Regulamento de IA da União Europeia, art. 5: https://artificialintelligenceact.eu/article/5/

Corpo e gestos

- Andar no lugar (GUD WIP e LLCM-WIP): https://pmc.ncbi.nlm.nih.gov/articles/PMC4303911
- Intenção de interagir (CHI 2014): https://juliaschwarz.net/assets/engagement/schwarz-chi14-engagement.pdf
- Kinect, modelo de interação: https://learn.microsoft.com/en-us/previous-versions/windows/kinect-1.8/dn188673(v=ieb.10)
- Cansaço do braço: https://hci.cs.umanitoba.ca/Publications/details/consumed-endurance-a-metric-to-quantify-arm-fatigue-of-mid-air-interactions
- MediaPipe Holistic: https://research.google/blog/mediapipe-holistic-simultaneous-face-hand-and-pose-prediction-on-device/
- Crianças se mexem diferente: https://init.cise.ufl.edu/wp-content/uploads/sites/775/2021/09/main.pdf
- Modelos de pose em bebês: https://arxiv.org/abs/2406.17382
- Lei 9.610/98: https://www2.camara.leg.br/legin/fed/lei/1998/lei-9610-19-fevereiro-1998-365399-publicacaooriginal-1-pl.html
- Regras do Spotify e do YouTube: https://developer.spotify.com/policy/ e https://developers.google.com/youtube/terms/developer-policies

Desempenho e câmera

- Versões do MediaPipe: https://github.com/google-ai-edge/mediapipe/releases
- Medições no Redmi Note 11S: https://github.com/open-ar-filter/ouaf/issues/83
- WebGPU, situação: https://github.com/gpuweb/gpuweb/wiki/Implementation-Status
- LiteRT.js: https://developers.google.com/edge/litert/web
- Câmeras no iPhone 17: https://dev.to/ruishan_yuian_63f1d154/iphone-17-and-18-pro-getusermedia-may-give-you-the-ultra-wide-front-camera-3pl6
- WebKit, permissão em app instalado: https://bugs.webkit.org/show_bug.cgi?id=215884
- Google Play, famílias: https://support.google.com/googleplay/android-developer/answer/9893335

IA

- PushupBench: https://arxiv.org/html/2604.23407v1
- Postura por modelos de vídeo: https://arxiv.org/html/2604.08294
- FitAQA: https://arxiv.org/html/2608.08736
- BioCoach (números → texto): https://arxiv.org/html/2603.26938
- Termos da API do Gemini: https://aistudio.google.com/docs/terms
- IA embutida do Chrome: https://developer.chrome.com/docs/ai/prompt-api
- Câmera falsa no Chromium: https://webrtc.github.io/webrtc-org/testing/

Mercado

- Nex Playground: https://www.thegamebusiness.com/p/we-want-a-nex-playground-in-every e https://www.nexplayground.com/safety-privacy
- Just Dance 2026, câmera: https://news.xbox.com/en-us/2025/10/14/just-dance-2026-camera-controller/
- Falhas do Kinect: https://gameinformer.com/b/features/archive/2014/05/29/10-ways-the-kinect-failed-out-of-our-living-rooms
- Sociedade Brasileira de Pediatria: https://portaldeboaspraticas.iff.fiocruz.br/biblioteca/menos-telas-mais-saude-atualizacao-2024/
- IBGE, internet pela TV: https://agenciadenoticias.ibge.gov.br/pt/agencia-noticias/44033-pela-primeira-vez-mais-da-metade-da-populacao-acessa-a-internet-pela-tv.html
