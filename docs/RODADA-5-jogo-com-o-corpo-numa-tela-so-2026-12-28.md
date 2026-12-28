# Rodada 5: jogo com o corpo numa tela só (o caso "jogo de estande")

28/Dez/2026. Pesquisa pedida pelo dono a partir de um material de curso sobre jogos de navegador feitos com o Claude e
controlados pelo corpo. Continua as rodadas 3 e 4. [oficial] = documentação da própria ferramenta; [notícia] = sites de
notícia e de jogos, não é fonte oficial; [medido] = teste de laboratório desta conversa.

## 1. Resumo

1. **A novidade é real e é pequena:** desde 22/Dez/2026 uma página feita dentro do Claude (um "artefato") pode pedir a
   câmera. A leitura do corpo continua sendo a mesma biblioteca que nós já usamos (MediaPipe). Não é o modelo de IA que
   enxerga a pessoa: ele só escreve o jogo.
2. **O caso mostra um terceiro jeito de usar o nosso motor, mais simples que os outros:** um aparelho só, com a câmera
   virada para quem joga e a tela na frente (notebook ligado na TV pelo cabo, ou computador de estande). Sem código de
   sala, sem retransmissor e sem o navegador antigo da TV. Vale estudar como "modo tela com câmera" do motor.
3. **Inclinar o corpo é um bom controle** [medido]: parado, o tronco balança só uns 3 a 4 graus na leitura; uma folga de
   5 graus já separa "inclinou" de "está em pé". A linha dos ombros é pior (5 a 9 graus de balanço).
4. **O pedido de exemplo tem uma pegadinha** [medido]: "um arquivo HTML só", "funciona sem internet" e "levar no pen
   drive" não combinam com leitura de corpo. Aberto direto da pasta, a câmera liga, mas o leitor de corpo não carrega.
5. **Artefato serve para protótipo e demonstração, não para os nossos jogos de criança:** a câmera não funciona nos
   aplicativos de celular do Claude e o compartilhamento público pode ser recusado.

## 2. O que saiu de novo

### Câmera nos artefatos do Claude

| Ponto | O que se sabe | Fonte |
|---|---|---|
| Quando | anunciado em 22/Dez/2026 | [notícia] |
| Onde | na web e no programa de computador, em todos os planos; empresas grandes precisam ligar | [notícia] |
| Permissão | cada página pede a câmera na primeira vez; ao permitir, a página recarrega | [oficial] |
| Celular | **nos aplicativos de celular do Claude e em partes do programa de computador a câmera não é entregue** | [oficial] |
| Compartilhar com todo mundo | "pode ser recusado" para página que usa câmera | [oficial] |
| Regra de boa conduta | pedir a câmera só depois de um clique, mostrar que está ligada, desligar ao terminar, e ter um plano B se for negada | [oficial] |
| Também existem | microfone, movimento do aparelho (giroscópio) e "sala" entre quem está com a página aberta | [oficial] |

A fonte [oficial] é a descrição da capacidade `camera` do serviço de artefatos, lida nesta conversa. Não achei página de
ajuda pública da Anthropic sobre isso.

### Os dois jogos citados

| | Snowboard (Snowbody, de Max Leiter) | Surfe em onda gigante (Leo) |
|---|---|---|
| Usa a câmera | sim | **não** |
| Como lê o corpo | modelos de pose do MediaPipe (nos créditos do jogo) | — |
| Desenho | three.js (3D) | WebGL "na unha" |
| Tamanho | cerca de 60 MB | — |
| Jogadores | um | — |
| Instrução na tela | "fique de lado e incline"; "nenhum vídeo é enviado" | — |
| Plano B | setas do teclado; tecla B volta para o corpo | — |
| Onde roda | só computador; a página avisa que celular e tablet podem não aguentar | só em vídeo; ainda não publicado |
| O pedido usado | **não publicado** | **não publicado** |

Tudo [notícia]. Não consegui ler as postagens originais no X (o site recusa leitura automática). Os detalhes finos
(calibração, quais pontos do corpo, limites) não estão publicados; o código de um jogo derivado está compactado e não dá
para afirmar nada dele. O "1 hora de trabalho" do surfe é relato do autor.

## 3. O que isso muda para o motor

### 3.1 Um terceiro modo: "tela com câmera"

O motor foi desenhado para **celular = câmera** e **TV = tela**. O caso de estande é outro arranjo:

| | Celular + TV (desenho atual) | Uma tela com câmera (caso novo) |
|---|---|---|
| Aparelhos | dois | um (notebook, computador, ou celular espelhado) |
| Pareamento | código de sala, retransmissor, canal direto | **nenhum** |
| Navegador | o da TV de 2021 (antigo) | o do computador (atual) |
| Atraso | rede no meio | só a leitura |
| Na casa do dono | TV LG + S24 | notebook no HDMI da TV |
| Fraqueza | tudo que as rodadas 2 a 4 mediram | precisa de computador; câmera de notebook é fraca e fica baixa |

Para o motor isso é quase de graça: os módulos `corpo`, `maos` e `rosto` já rodam no aparelho que tem a câmera. Falta só
permitir que o mesmo aparelho também desenhe, sem `sala`. Pendência 36.

### 3.2 Inclinar o corpo como controle [medido]

Usei os pontos de corpo das 48 gravações da rodada 4 para medir o quanto a leitura "balança" quando a pessoa **não**
está inclinando (não há gravação rotulada de inclinação, então a medida é do ruído, não do acerto).

| Sinal | Balanço com a pessoa parada | Balanço com a pessoa pulando ou agachando |
|---|---|---|
| Ângulo do tronco (meio dos ombros até meio do quadril) | 3,6° | 2,6° |
| Linha dos ombros | 8,7° | 5,2° |
| Tremor de um quadro para o outro (tronco) | 0,5° | 0,7° |

(95 % do tempo dentro do valor; mediana de 35 e 68 trechos.)

O que tirar disso:
- **Usar o tronco, não os ombros.** Mexer os braços entorta a linha dos ombros sem a pessoa inclinar.
- **Folga parada de 5 graus**, e direção cheia por volta de 20 a 25 graus (este segundo número é chute a testar).
- **Calibrar no começo:** a pessoa parada tem um desvio próprio de 1 a 2 graus (postura e câmera torta).
- **Trava de leitura inválida:** em alguns trechos o leitor perde a pessoa e o ângulo salta para 90° ou 180°. Sem uma
  trava ("só vale se ombros estão acima do quadril e o tronco tem tamanho normal"), o personagem dá um tranco.
- O tremor é baixo: suavização leve basta, não precisa de filtro pesado (que atrasa o comando).

Não medido: pessoa **de lado** para a câmera (como o snowboard pede), criança, e gente passando atrás.

### 3.3 A pegadinha do "arquivo só, sem internet, no pen drive" [medido]

Abri uma página com câmera e leitor de corpo direto da pasta (`file://`), como se viesse de um pen drive:

| Jeito de abrir | Câmera | Leitor de corpo |
|---|---|---|
| Duplo clique no arquivo | liga | **não carrega** (o navegador bloqueia a leitura dos arquivos vizinhos) |
| Navegador aberto com a opção que libera arquivos locais | liga | funciona |
| Servidor local pequeno na máquina (não testado aqui; é o que o kit e os jogos já usam) | — | — |

Para um jogo de estande com corpo existem três saídas: (a) publicar num endereço https e guardar tudo no aparelho antes
(o que os nossos jogos fazem com o `sw.js`); (b) um atalho que abre o navegador com a opção certa; (c) embutir a
biblioteca e o modelo dentro do HTML, que passa de 20 MB. "Um arquivo HTML só" só é honesto para jogo de teclado, ou
para detecção simples sem biblioteca (diferença entre quadros), que não sabe o que é tronco.

### 3.4 Artefato do Claude: para que serve e para que não serve

| Serve | Não serve |
|---|---|
| Protótipo rápido de uma ideia de jogo, para o dono ver no computador | Jogo de criança no celular (câmera não é entregue nos aplicativos) |
| Demonstração para um cliente, com link | Produto público: o compartilhamento aberto pode ser recusado |
| Testar uma regra de jogo antes de pôr no `kids` | Uso sem internet em evento |
| | Qualquer coisa que precise das regras da SolverONE (idiomas, AssistONE, `sw.js`) |

Conclusão: **os jogos continuam em solverone.com.br**. O artefato vira bancada de ideias.

### 3.5 O pedido de exemplo, revisto para o nosso caso

O pedido do material é bom na forma (regra em 3 linhas, plano B no teclado, "está certo quando", "não invente"). O que
falta nele, pelo que as rodadas 2 a 5 mediram:

1. **Dizer como ler o corpo:** biblioteca de pose, modelo leve, copiada junto (não buscada na internet), e barrar as
   métricas que ela manda (rodada 4, seção 4).
2. **Dizer qual sinal:** ângulo do tronco, folga de 5°, calibração de 2 segundos com a pessoa parada.
3. **Escolher uma pessoa só:** a maior e mais central; ignorar quem passa atrás. Em feira isso decide tudo.
4. **Distância e moldura:** mostrar um contorno na tela e só começar quando ombros e quadril aparecem.
5. **Piso de velocidade:** 15 leituras por segundo bastam (rodada 4); abaixo disso, avisar e cair para o teclado.
6. **Trava de leitura inválida** (3.2) e "sem ninguém por 5 segundos, volta para a tela de chamada".
7. **Tirar o "arquivo só + sem internet"** ou trocar pelo jeito certo de levar (3.3).
8. **Aviso de câmera na própria tela**, não só no cartaz: "a câmera é usada para jogar; nada é gravado nem enviado".

## 4. O lado de negócio (ideia, não é plano)

- Existe mercado no Brasil de jogo de marca para estande, e ele vende **por evento, sob orçamento**; ninguém publica
  tabela. Uma referência pública: projetos com realidade estendida a partir de R$ 10 mil. Outra: um estande de 4 dias
  registrou 7.562 jogadas e 5.128 cadastros; o comprador mede custo por interação. [notícia]
- A maioria dos totens alugados é de toque, **sem câmera**. Jogo com o corpo é diferencial, e é exatamente o que o motor
  faz.
- **Lei:** imagem tratada só no aparelho e não gravada é o melhor cenário, mas o aviso é obrigatório; ranking com nome
  ou telefone é coleta de dado pessoal e pede consentimento e finalidade; em evento aparece criança, e aí valem os
  cuidados das rodadas 2 e 3.
- Isso seria uma **linha de produto nova** na SolverONE. Não foi decidido nem começado; fica como ideia para o dono
  (pendência 38), pela regra zero.

## 5. O que continua sem resposta

| Pergunta | Como responder |
|---|---|
| Os pedidos originais dos dois autores | não foram publicados |
| Como o snowboard calibra e que limites usa | só jogando e olhando; o código não é legível |
| Inclinação com a pessoa de lado, com criança, com gente atrás | gravação de pontos em casa (pendência 35) |
| Câmera de notebook a 2 metros, na sala do dono | 5 minutos com o notebook no HDMI |
| Se um artefato com câmera abre para outra pessoa pelo link | publicar um de teste e abrir em outra conta |

## 6. Fontes

- Capacidades `camera`, `motion` e `room` do serviço de artefatos do Claude (lidas nesta conversa em 28/Dez/2026).
- AlphaSignal, "Anthropic's Claude Artifacts Now Access Your Camera and Microphone" (22/Dez/2026).
- Creators Toolbox, "Claude releases Camera Apps" (23/Dez/2026).
- Neon Game Wall, página do Snowbody; Runtime Wire, duas notas sobre o Snowbody.
- GitHub `JackChen-me/awesome-claude-opus-5.6-games` (lista de jogos; o Snowbody é o único com câmera e não traz o pedido).
- GitHub `playsnowsurfer/playsnowsurfer.github.io` (jogo derivado; créditos).
- Postagem de Leo (@Leo_Elory) no X, 21/Dez/2026, pelo resumo de busca.
- Grua Events, "Quanto custa uma ativação de marca?"; metaKosmos; Fliperô; Sonser; TotemRJ (mercado de estande no Brasil).
