# Motor CamTV — pendências (lista oficial e viva)

Item novo entra no fim, com o próximo número (números não mudam nem são reaproveitados). Criada em 19/Nov/2026.

**Situações:** 🟡 aberta · 🔵 em andamento · ⏸ aguardando decisão do dono · ✅ feita (com a versão)

As seções citadas são do relatório `docs/RELATORIO-motor-de-pose-TV-LG-2026-11-19.md`. "Rodada 2" é o
relatório `docs/RELATORIO-rodada-2-TV-rosto-gestos-espelhamento-2026-12-23.md`. "Rodada 3" é
`docs/RODADA-3-kit-de-testes-e-correcoes-2026-12-23.md` (kit de testes, guia da TV e correções; onde discordar da rodada 2, vale a 3).
"Rodada 4" é `docs/RODADA-4-movimentos-salas-e-correcoes-2026-12-24.md` (movimentos medidos, conserto das salas, correções; vale sobre a 3).
"Rodada 5" é `docs/RODADA-5-jogo-com-o-corpo-numa-tela-so-2026-12-28.md` (jogo com o corpo num aparelho só, câmera nos artefatos, inclinar como controle).

| # | Pendência | Origem | Situação |
|---|---|---|---|
| 1 | **Decisão do dono:** aprovar (ou ajustar) a estrutura de pastas e a interface propostas no `ARQUITETURA.md` (seções 4 e 5), e os ids de interruptor sugeridos (`camera-corpo`, `camera-maos`, `modo-tv`, `ensinar-gesto`) | Pesquisa de 19/Nov/2026 | ✅ aprovada pelo dono em 19/Nov/2026 ("aprovo tudo"): estrutura, interface e ids de interruptor valem como estão no `ARQUITETURA.md` |
| 2 | **Fase 0, diagnóstico (1 dia):** página que roda na TV LG e no Galaxy S24 e responde as 12 perguntas da seção 15: navegador exato da TV e o que ele suporta; WebRTC conecta?; `wss://` na casca; cache na casca; tempo de carga casca x empacotado; quadros por segundo do canvas na TV; Three.js do `motor-pixel` no Chromium 79; modo jogo vale para apps?; leituras por segundo no S24 (leve e completo); queda por calor em 20 minutos; câmera grande-angular acessível? | Pesquisa, seção 15 | 🟡 aberta · #1 aprovado; o dono só consegue testar a partir de segunda, 23/Nov/2026, à noite (talvez). A página pode ser escrita antes, para ele só abrir e anotar |
| 3 | **Fase 1, protótipo mínimo (1 a 2 dias):** `exemplos/esqueleto-no-celular.html` e `exemplos/esqueleto-na-tv.html`. O celular lê a pose e manda pacotes compactos; a TV mostra QR, desenha o esqueleto com interpolação e mostra o cano em uso e o atraso. Sucesso: atraso abaixo de 200 ms por 5 minutos, nos dois canos | Pesquisa, seção 14 | 🟡 aberta (depende do #2) |
| 4 | **Fase 2, núcleo 1.0:** `nucleo`, `camera`, `corpo`, `suave`, `medidas`, `gravador`, `motor.js`, `manifesto.json`, exemplos e testes com gravações. Copiar o MediaPipe (versão atual) para `1.0/libs/` | Pesquisa, seção 13 | 🟡 aberta |
| 5 | **Gravações de teste:** gravar clipes de pontos (sem imagem) de agachamento, polichinelo, prancha, flexão e afundo, anotados com o número de repetições, para regular filtros e limites | Pesquisa, seção 7.7 | 🟡 aberta |
| 6 | **Fase 3, RiseONE:** trocar o bloco "43. Espelho com câmera" pelo motor; contagem de repetições com calibração por pessoa; pedir a vista certa (de lado) por exercício; dicas relativas. Corrige: esqueleto piscando, ângulos distorcidos, MediaPipe vindo de CDN | Pesquisa, seções 3.2 e 7 | 🟡 aberta (conversa no repositório `rise-one`) |
| 7 | **Fase 4, `sala` + `tv` + `desenho`:** pareamento por QR e código com segredo longo, dois canos com troca automática, relógio combinado, navegação por setas, saída pelo Voltar. Resolve as pendências 59 e 60 do `kids` | Pesquisa, seções 6 e 8.3 | 🟡 aberta |
| 8 | **Cota do cano reserva:** o Supabase grátis dá 2 milhões de mensagens/mês (~18 h a 30 por segundo) e 100 por segundo no projeto inteiro. Mandar 15 por segundo no reserva; se o WebRTC não funcionar na LG, pesquisar um retransmissor próprio barato | Pesquisa, seção 6.2 | 🟡 aberta (depende do #2) |
| 9 | **Fase 5, Purpurina:** desfile como página da TV, camarim no celular. Enquanto isso, cabo USB-C → HDMI resolve sem código | Pesquisa, seção 9 | 🟡 aberta (conversa no repositório `kids`) |
| 10 | **Fase 6, Dança na Sala:** comparação de poses por direção dos membros, nota por passo com janela de ±250 ms e termo de movimento; uma coreografia própria (gravada por nós, não baixada do YouTube); parar de mandar vídeo para a TV | Pesquisa, seção 7.5 | 🟡 aberta (conversa no repositório `kids`) |
| 11 | **Fase 7, `ensinar` + `maos` + `ponteiro`:** modo ensinar gesto (k-NN sobre pontos, treinado no celular), os 8 gestos prontos, ponteiro tipo Wii com clique por permanência | Pesquisa, seções 7.6 e 11 | 🟡 aberta |
| 12 | **Fase 8, outras marcas e loja:** cascas Samsung (Tizen) e Android TV; conferir no LG Seller Lounge se o Brasil aceita pessoa física, documentos, regras para app infantil, prazo, e se app com WebRTC passa | Pesquisa, seções 8.4 e 8.6 | ⏸ aguardando o dono (decidir se quer loja) |
| 13 | **Mudar as cascas `tv-lg*` e o `instalar-lg.py`** do repositório `kids` para `cascas/lg/` deste motor, e rodar o instalador da SolverONE numa TV real (até hoje só o original do free-my-tv foi testado) | Planilha, itens 62 e 63 | 🟡 aberta |
| 14 | **Privacidade:** texto do aviso antes da câmera (PT, EN, ES), indicador de câmera ligada, e validação com advogado antes de qualquer coleta, em especial nos apps infantis | Pesquisa, seção 10 | ⏸ aguardando o dono |
| 15 | **SignDETR:** se um dia formos copiar código de lá, confirmar a licença com o autor (o README diz MIT, mas não há arquivo de licença). Hoje só a ideia do "modo ensinar" é aproveitada | Pesquisa, seção 11 | 🟡 aberta (baixa prioridade) |
| 16 | **Publicação:** decidir quando este repositório passa a ser servido em `solverone.com.br/motor-camtv/` e cadastrar o motor no RootifyONE, no ArchONE e no EaglePlanONE | Sincronia de 19/Nov/2026 | ⏸ aguardando o dono |
| 17 | **Fase 0 revista:** a lista de testes na TV e no S24 ficou mais curta e mais certeira (10 itens). Substitui as 12 perguntas do #2 quando a página for escrita | Rodada 2, seção 10 | 🟡 aberta (junto com o #2) |
| 18 | **Teste automático do lado da TV no Chromium 79:** todo arquivo de `sala`, `tv`, `desenho` e das cascas roda num Chromium 79 e acusa erro de sintaxe (uma `?.` de biblioteca de terceiros derruba a página). Material em `docs/laboratorio-2026-12-23/` | Rodada 2, seção 2 | ⏸ aguardando o dono (proposta) |
| 19 | **Avisar a conversa do `kids`:** `libs/supabase.js` não carrega no Chromium 79 (erro de sintaxe), então a sala da Bagunçolândia e da Dança na Sala não funciona na TV de 2021. Causa certa da pendência 60 de lá; conserto barato | Rodada 2, seção 2.2 | 🟡 aberta (recado para o repositório `kids`) |
| 20 | **Avisar a conversa do `motor-pixel`:** os exemplos usam `await` solto no topo do módulo, que o Chromium 79 não aceita. Se o motor de desenho for usado na TV de 2021, o exemplo precisa de outra forma de carregar | Rodada 2, seção 2.2 | 🟡 aberta (recado para o repositório `motor-pixel`) |
| 21 | **Retransmissor próprio (Cloudflare, plano grátis) como cano de reserva:** 1 sala = 1 objeto, cerca de 18 h de sala por dia de graça. Bilhete curto assinado, pacotes de tamanho fixo, confirmação na TV. Fecha a dúvida do #8 | Rodada 2, seções 3.4 e 3.5 | ⏸ aguardando o dono (integração nova: regra zero) |
| 22 | **Módulo `rosto`:** expressões (boca, sorriso, piscar, sobrancelha) e posição da cabeça como controle de jogo; maquiagem e cor de cabelo por cima (Purpurina, Peluqueria). Sem identidade, sem idade, sem emoção | Rodada 2, seção 5 | ⏸ aguardando o dono (módulo novo na estrutura aprovada) |
| 23 | **Movimentos de jogo e "modo energia":** a tabela de 17 movimentos (andar no lugar, pular, agachar, palma, girar, estátua...) e a queda para energia de movimento quando os pontos estão ruins. Números só valem depois de afinados com gravações | Rodada 2, seções 6.2 e 6.3 | ⏸ aguardando o dono (proposta) |
| 24 | **Ferramentas de teste antes da lógica:** gerador de pontos sintéticos, reprodutor em Node com relógio falso e teste de navegador com câmera falsa | Rodada 2, seção 8.4 | ⏸ aguardando o dono (proposta) |
| 25 | **Atualizar o MediaPipe de 0.10.14 para 1.5.0 com cuidado:** sempre passar o caminho da nossa cópia (a 1.5.0 busca no servidor do Google se não passar); ler o que a "estrutura de registro" da 1.0.0 faz; retestar o segundo plano (worker) | Rodada 2, seção 7.1 | 🟡 aberta (entra no #4) |
| 26 | **Escolher o modo mais rápido ao abrir** (com ou sem placa gráfica, 2 s cada) e descer de degrau quando o celular esquentar | Rodada 2, seção 7.2 | 🟡 aberta (entra no #4) |
| 27 | **Decisões do dono que a rodada 2 levantou:** (a) comprar ou não um stick Google TV (cerca de R$ 510 a 684) para servir de "cérebro" da TV; (b) tirar a caixa BTV da rede da casa; (c) conferir com advogado o aviso aos pais e as obrigações do ECA Digital; (d) conferir as duas patentes de contagem antes de produto comercial | Rodada 2, seções 4, 6.7 e 9.3 | ⏸ aguardando o dono |
| 28 | **Regra do motor: barrar as métricas da biblioteca de visão.** Toda página que carrega `corpo`, `maos` ou `rosto` leva `connect-src` sem `odml.pa.googleapis.com`, e um teste automático confere que nenhum pedido sai. Medido: a biblioteca tenta enviar cerca de 90 bytes por minuto; os seis jogos atuais já barram | Rodada 3, seção 2 | ⏸ aguardando o dono |
| 29 | **Descanso de tela da TV:** a página não consegue impedir (LG). O módulo `tv` precisa de um jeito (vídeo de fundo em tela cheia, ou aviso). Medir o tempo com o kit | Rodada 3, seção 3 | 🟡 aberta (depende do #30) |
| 30 | **Rodar o kit de testes na TV e no S24** (`FeatureTesting/camtv-fase0/`, roteiro no README de lá) e colar o resultado na conversa. A página da fase 0 (itens 2 e 17) está escrita, publicada e ensaiada em laboratório | Rodada 3, seção 1 | ⏸ aguardando o dono |
| 31 | **Corrigir no texto para os pais e no checklist de lei** o que a rodada 3 corrigiu: não há presunção no decreto; serviço de baixo risco não precisa aferir idade; art. 22 fala de publicidade | Rodada 3, seção 4 | 🟡 aberta |
| 32 | **(Sem urgência desde 28/Dez: a conversa do `kids` mediu a Bagunçolândia abrindo a sala, pareando e jogando no Chromium 79; falta a TV de verdade.)** **Consertar as salas dos jogos na TV de 2021:** trocar `abrirServidor` do `sala-rede.js` do `kids` pela versão sem biblioteca (pronta e testada), reescrever o teste de lá e tirar `libs/supabase.js` das páginas. É trabalho da conversa do `kids` | Rodada 4, seção 3 | 🟡 aberta (proposta pronta) |
| 33 | **Detectores de gesto do motor:** começar pelas regras medidas (régua pelo maior tronco recente, chão medido, pulo, agachar, joelho alto, braços para cima, energia com limite 1,0) e 15 leituras por segundo como piso | Rodada 4, seção 2 | 🟡 aberta |
| 34 | **Contar repetições** pede outra técnica (picos do sinal com pequeno atraso); o detector ao vivo erra de 13 % a 55 % | Rodada 4, seção 2 | 🟡 aberta |
| 35 | **Repetir a medição com criança e em casa**, com gravações de pontos feitas pelo kit; e fazer a versão em JavaScript do reprodutor (completa o item 24) | Rodada 4, seção 2 | 🟡 aberta |
| 36 | **Modo "tela com câmera":** o mesmo aparelho lê o corpo e desenha, sem `sala` (notebook no HDMI, computador de estande). Decidir se entra na interface 1.0 | Rodada 5, seção 3.1 | 🟡 aberta (decisão do dono) |
| 37 | **Gesto "inclinar" no motor:** ângulo do tronco, folga de 5°, calibração parada, trava de leitura inválida, escolher uma pessoa só | Rodada 5, seção 3.2 | 🟡 aberta |
| 38 | **Ideia de negócio: jogo de marca para estande, controlado pelo corpo.** Linha de produto nova; só ideia, nada decidido | Rodada 5, seção 4 | 🟡 aberta (decisão do dono) |
| 39 | **Rodar o protótipo "Inclina!" no celular** (`FeatureTesting/camtv-inclina/`): jogar, fazer a medição guiada e colar o relatório na conversa. Com os números, afinar folga, direção cheia, pulo e agachamento, e só então pedir o visual ao Motor PIXEL | Rodada 5; README do protótipo | 🟡 aberta (dono) |
| 40 | **Instalar o aplicativo da TV LG** (`app-lg/`, versão 0.1.0) na TV e dizer se o menu abre e as setas funcionam | `app-lg/README.md` | 🟡 aberta (dono) |
| 41 | **Botão "transmitir" (Google Cast)** como opção do motor: o celular toca no ícone e o jogo abre na TV sem código. Só funciona em Chromecast, Google TV ou TV com Chromecast embutido (a LG de 2021 do dono não tem). Exige cadastro de desenvolvedor na Google (taxa única) e registro do receptor: regra zero antes de começar | Rodadas 2 e 3 | 🟡 aberta (decisão do dono) |

## Histórico das entregas

- **30/Dez/2026:** `CONTINUAR-AQUI.md`, a passagem para a outra conta do Claude (estado, testes do dono e passo a passo).
  O teste do botão "transmitir" (item 41, com o "pode" do dono) está em `FeatureTesting/camtv-cast/`.

- **29/Dez/2026:** primeiro código do repositório fora do motor: `app-lg/`, aplicativo de TV LG com o menu dos jogos
  (0.1.0, ensaiado no Chromium 79, não instalado em TV); itens 40 e 41.

- **28/Dez/2026 (terceira entrega):** "Inclina!" 0.1.1 depois da primeira medição num celular (folga 3°, cheio 13°; régua do
  corpo consertada); prompt para o jogo 3D em `docs/PROMPT-jogo-3d-com-o-corpo-2026-12-28.md`.

- **28/Dez/2026 (segunda entrega):** protótipo "Inclina!" publicado em `FeatureTesting/camtv-inclina/` (um aparelho só: inclinar,
  pular e agachar, com medição guiada), ensaiado em laboratório; item 39. Nenhum código do motor.

- **31/Dez/2026:** só registro (documentos): o teste de 30/Dez/2026 na TV LG de verdade entrou no `CONTINUAR-AQUI.md`. O aplicativo 0.1.0 instalou e abriu, setas e OK funcionam (item 40: falta o Voltar, cada jogo e o caminho da instalação); o kit 0.2.0 rodou na TV e no celular (item 30: falta o teste de 5 minutos e repetir o 3b com o kit 0.2.1); o canal direto celular-TV não abriu e o retransmissor foi bem. Relato de outra conversa, uma rodada só. Nenhum código mudou.

- **28/Dez/2026:** rodada 5: pesquisa do caso "jogo com o corpo numa tela só" (câmera nos artefatos do Claude, o jogo de
  snowboard, inclinar como controle medido, a pegadinha do pen drive, mercado de estande); itens 36 a 38.

- **24/Dez/2026:** rodada 4: movimentos de jogo medidos em 48 gravações públicas, conserto das salas dos jogos para a TV de
  2021 (proposta testada), métricas da biblioteca de visão abertas, correção da Samsung, kit 0.2.0 com rosto e mãos; itens 32 a 35.

- **23/Dez/2026 (segunda entrega):** kit de testes da fase 0 publicado em `FeatureTesting/camtv-fase0/` e ensaiado; rodada 3
  com o guia prático da TV, o achado das métricas da biblioteca de visão e as correções da rodada 2; itens 28 a 31.
- **23/Dez/2026:** rodada 2 de pesquisa (TV, rosto, braços e gestos, espelhamento, uso de IA, mercado e lei), com testes de
  laboratório num Chromium 79. Relatório e material em `docs/`. Pendências 17 a 27 novas. Nenhum código do motor.
- **19/Nov/2026:** o dono aprovou a proposta (fecha o #1) e o merge da documentação na `main`.
- **19/Nov/2026:** pesquisa concluída e documentação inicial (README, ARQUITETURA, PENDENCIAS, CREDITOS, CLAUDE e o
  relatório em `docs/`), na branch `claude/great-ritchie-m2yprb`. Nenhum código do motor.
