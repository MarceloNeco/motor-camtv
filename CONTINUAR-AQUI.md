# Continuar aqui — passagem de 30/Dez/2026 (atualizada em 31/Dez/2026 com o teste na TV)

Para a conversa nova (outra conta do Claude) que assume o **motor de câmera e TV** (`MarceloNeco/motor-camtv`).
Leia este arquivo inteiro e o `CLAUDE.md`. Se tiver acesso ao repositório privado `frentes`, leia também
`passagens/camtv.md`, que junta as duas conversas deste assunto. O resto só quando a tarefa pedir.

## Como falar com o dono

- Marcelo não é desenvolvedor. Português simples e **curto**: ele já reclamou de texto longo.
- **Um passo por vez.** Mande um, espere a resposta, mande o próximo.
- Um teste por vez, com o link na mensagem e dizendo em qual aparelho. Sempre que passar um texto para colar, diga onde.
- Diga o que não foi testado. Não invente resultado nem passo: se não souber, confira na fonte.

## O que já existe

| O quê | Onde | Estado |
|---|---|---|
| Medição e jogo "Inclina!" 0.2.0 | https://solverone.com.br/FeatureTesting/camtv-inclina/ | A 0.2.0 ainda não foi medida no celular |
| Transmitir (Chromecast) 0.1.0 | https://solverone.com.br/FeatureTesting/camtv-cast/ | Nunca rodou num Chromecast |
| Aplicativo da TV LG 0.1.0 | pasta `app-lg/` | **Instalou e abriu na TV LG em 30/Dez/2026; setas e OK funcionam** (relato; ver "Teste na TV de verdade") |
| Kit de testes da TV | https://solverone.com.br/FeatureTesting/camtv-fase0/ | Rodou na TV e no celular em 30/Dez/2026 (kit 0.2.0, uma rodada); o 0.2.1 está no ar e falta repetir só o teste 3b |

O código das páginas fica no repositório `MarceloNeco/FeatureTesting`. O motor em si (`1.0/`) ainda não tem código.
O jogo do slide e a Bagunçolândia (repositório `kids`) são de **outras conversas**: aqui não se mexe neles.

## Teste na TV de verdade — 30/Dez/2026 (registrado em 31/Dez/2026)

Relato que chegou por recado entre conversas: quem registrou não viu a TV nem o texto bruto do kit. Kit 0.2.0, **uma
rodada só** (uma segunda rodada do corpo deu números diferentes). Os números crus estão no repositório privado
`frentes`, em `passagens/camtv-medicao-tv-2026-12-30.md`.

- **Aplicativo SolverONE 0.1.0:** instalou e abriu na TV LG; setas e OK funcionam. **Falta saber:** por qual caminho
  foi instalado, se o Voltar volta e se cada jogo abre.
- **A TV:** Chromium 79, 1920x1080, 4 núcleos, 1 GB. Desenho simples a 51 quadros por segundo e 3D (WebGL) a 48, com 4
  ou 5 travadas. Confirmado que **não tem** `gap` em flex, `:has()`, `?.`, `??`, `aspect-ratio`, tela acesa (Wake Lock),
  WebGPU nem SIMD no WebAssembly. **Tem** WebGL 2, WebRTC, WebSocket, service worker, H.264 e VP9. Nenhuma tecla do
  controle foi testada.
- **Retransmissor (o cano reserva):** 100 mensagens de 100; atraso do meio 49 ms, pior caso 114 ms; a sala abriu em
  menos de 0,2 s nos dois lados.
- **Canal direto celular-TV: não abriu** em nenhum dos dois modos, em 12 segundos. **Por enquanto o caminho é o
  retransmissor.**
- **Corpo, no celular:** de 19 a 30 leituras por segundo conforme a biblioteca e o modelo; corpo visto em 100 % do
  tempo (outra rodada: 18,6 leituras e 94 %).
- **Mãos:** perto e longe, de 84 % a 100 % de acerto (palma, punho, joinha, V); custo de 77 a 122 ms por leitura.
- **Rosto:** sorriso e sobrancelha dão sinal forte; piscar é fraco; a 2 metros o rosto foi visto em 8 % do tempo. Boca
  aberta, bochecha e inclinar a cabeça deram zero. **Causa provável, não provada:** a pessoa não via o pedido na tela.
  O kit 0.2.1 (câmera em tela cheia, pedido por cima) mudou isso; repetir o teste 3b é o que responde.
- **Não feito:** teste de 5 minutos, descanso de tela, teclas do controle, casca do Bolinho de Chuva.
- O menu do aplicativo da TV não muda por aqui: o dono achou o menu ruim e trata disso na conversa do `kids` (30/Dez).

## Tarefa A — medir o Inclina! 0.2.0 (só celular, 3 minutos)

1. Abrir o link no Chrome do celular, com o celular em pé, a uns 2 metros, com os pés aparecendo.
2. Tocar em **Medir a precisão**, seguir a tela, copiar o relatório e colar na conversa.

O que olhar: pulo 5 de 5, agachamento 3 de 3, braço 5 de 5. As cinco medições anteriores, no mesmo celular:

| Versão | Balanço parado | Inclina esq./dir. | Tempo até o alvo | Pulos | Agachamentos |
|---|---|---|---|---|---|
| 0.1.0 | 0,8° | 13,3° / 17,8° | 2,2 s | 0 de 5 | 0 de 3 |
| 0.1.1 | 1,4° | 9,7° / 10,4° | 2,25 s | 6 de 5 | 3 de 3 |
| 0.1.2 | 0,4° | 7,5° / 6,6° | 1,82 s | 5 de 5 | 3 de 3 |
| 0.1.3 | 2° | 14,5° / 8,9° | 0,96 s | 5 de 5 | 1 de 3 |
| 0.1.4 | 0,7° | 13,3° / 8,5° | 1,31 s | 3 de 5 | 2 de 3 |

Limites em uso (`LIM`, no topo do `jogo.js`): folga 3°, direção cheia 10°, pulo 0,12, agachamento 0,28, braço 0,3.
Dúvidas abertas: a queda de um pulo pode contar como agachamento (se acontecer, subir o limite do agachamento); o alvo
do centro não mede nada, porque a folga segura a bolinha no meio (o dono notou). Punho
que pisca na leitura conta como vários braços (achado da conversa do Slide, conserto ainda não feito aqui). Duas pessoas
juntas, medido pela conversa do `kids`: a biblioteca vê as duas em 28 % das leituras; um leitor por metade da imagem, 94 %.

## Tarefa B — instalar o aplicativo na TV LG

A TV é uma LG de 2021 (webOS 6). O computador precisa estar **na mesma rede da TV**: a nuvem não alcança.
Na TV, abrir o aplicativo **Developer Mode** e deixar ligado (se a sessão venceu, estender).

**No computador do Free My TV** (a ferramenta e a TV já devem estar cadastradas nele):

1. Baixar https://github.com/MarceloNeco/motor-camtv/raw/main/app-lg/br.com.solverone.tv_0.1.0_all.ipk
2. No terminal, ver o nome da TV: `ares-setup-device --list`
3. Na pasta do arquivo: `ares-install --device NOME br.com.solverone.tv_0.1.0_all.ipk`
4. Abrir: `ares-launch --device NOME br.com.solverone.tv`

**No MacBook** (começa do zero):

1. Instalar o Node.js pelo instalador de https://nodejs.org (versão LTS).
2. No Terminal: `npm install -g @webos-tools/cli` (se der erro de permissão, repetir com `sudo` na frente).
3. Cadastrar a TV: `ares-setup-device`, escolher **add**. Nome `tv`, o IP que aparece no Developer Mode, porta `9922`,
   usuário `prisoner`, senha em branco.
4. No Developer Mode da TV, ligar o **Key Server**. No Mac: `ares-novacom --device tv --getkey` e digitar a passphrase
   que aparece na TV.
5. Baixar o arquivo do aplicativo e seguir os passos 3 e 4 de cima, com o nome `tv`.

**O IP e a passphrase são digitados só no computador: nunca na conversa nem no repositório, que é público.**
Conferir depois: o menu abre? As setas e o OK funcionam? O Voltar volta? Os jogos abrem?
Limite: no modo desenvolvedor o aplicativo some quando a sessão vence. As salas da Bagunçolândia e da Dança
na Sala já abrem no Chromium 79 de laboratório (conversa do `kids`, 28/Dez); na TV de verdade falta confirmar.
Aproveite para medir em quanto tempo a TV liga o descanso de tela com o menu parado (item 29).

## Tarefa C — botão "transmitir" (Chromecast)

O dono tem um Chromecast, "não tão novo", preso atrás da TV, e já deu o "pode". Ele prefere não desmontar nada.

1. No Chrome do computador: https://cast.google.com/publish, entrar com a conta Google e pagar os 5 dólares do cadastro.
2. **Add New Application → Custom Receiver**. Nome `SolverONE`. Endereço
   `https://solverone.com.br/FeatureTesting/camtv-cast/tv.html`. Anotar o **Application ID** (8 letras; não é segredo).
3. Número de série sem tirar o aparelho: nessa mesma página, transmitir a aba para o Chromecast. A TV mostra e fala o número.
4. **Add New Device** com esse número. Esperar 15 minutos até **Ready for Testing**. Desligar e religar o Chromecast.
5. No celular, na mesma rede: abrir o link do transmitir, digitar o código, **Guardar**, tocar no ícone, escolher o
   Chromecast, arrastar a bolinha, **Medir por 10 segundos** e colar o relatório.

O que olhar: atraso de ida e volta e quadros por segundo da TV. O comando vem do dedo; a câmera entra depois disso
confirmado. A opção `disableIdleTimeout` do `tv.html` não foi achada nas páginas da Google consultadas: se o
Chromecast fechar a página sozinho, comece por aí. Um cadastro serve para todos os apps; o endereço é trocado depois
por uma página única da SolverONE.

## Qual modelo usar

- **Haiku:** guiar as tarefas A, B e C passo a passo, ler relatórios e anotar resultado no `PENDENCIAS.md`.
- **Opus ou Fable:** mudar o `jogo.js`, os limites dos gestos, as páginas da TV, o motor `1.0/` e pesquisas novas.

Se uma medição vier ruim, o Haiku anota os números e diz ao dono para trocar de modelo, em vez de mexer nos limites.

## Onde aprofundar

`PENDENCIAS.md` (itens 32 a 41) · `docs/RODADA-4-…` (gestos medidos e salas) · `docs/RODADA-5-…` (jogo com o corpo) ·
`docs/RODADA-3-…` (TV e kit) · `app-lg/README.md` · `FeatureTesting/camtv-inclina/README.md` e `camtv-cast/README.md`.
