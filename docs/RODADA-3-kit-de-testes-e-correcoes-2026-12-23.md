# Rodada 3 (23/Dez/2026): kit de testes pronto, guia prático da TV e correções da rodada 2

Complementa `RELATORIO-rodada-2-TV-rosto-gestos-espelhamento-2026-12-23.md`. Onde este arquivo e a rodada 2 discordam,
**vale este**. Marcas: [medido] rodei nesta sessão · [fonte] li na página original · [2ª mão] imprensa ou resumo de busca.

## 1. O kit de testes da fase 0 está no ar

- TV: `solverone.com.br/FeatureTesting/camtv-fase0/tv.html` · celular: lê o quadrado da TV.
- Roteiro passo a passo (15 minutos): `FeatureTesting/camtv-fase0/README.md`.
- O dono só abre, toca nos botões e cola o resultado na conversa. Nada de instalar, nada de modo desenvolvedor.

O que o kit responde, na TV e no celular de verdade:

| Pergunta em aberto | Como o kit responde |
|---|---|
| Que navegador a TV tem de fato (79? outro?) | mostra e anota o agente do navegador e 25 funções |
| A TV desenha a 60 quadros por segundo? | 5 s de canvas (3 bonecos de 33 pontos) e 5 s de WebGL (3.000 triângulos), em 1920×1080 |
| Que teclas do controle chegam à página? | anota o código de cada tecla apertada; a tela pisca |
| O retransmissor serve? | 100 idas e voltas a 10 por segundo |
| O canal direto (WebRTC) abre na TV? | duas tentativas: só rede de casa, e com STUN; 300 pacotes de 138 bytes a 30 por segundo; anota o tipo de caminho, nunca o endereço |
| A TV precisa da "linha tirada" do SDP? | tenta normal; se falhar, tira `extmap-allow-mixed` e anota |
| Quão rápida é a leitura do corpo no celular? | 4 configurações de 10 s: biblioteca antiga e nova, modelo leve e completo, placa de vídeo e processador |
| O celular esquenta? | 5 minutos na melhor configuração, custo a cada 30 s e bateria |
| A TV apaga a página (descanso de tela)? | anota cada sumiço com a hora |
| Qual o atraso do toque até a TV? | botão "Piscar a TV", para filmar em câmera lenta |

**Ensaio [medido]**, com a TV num Chromium 79.0.3945 e o celular num Chromium atual com câmera falsa, na mesma máquina,
**pelo endereço publicado**: páginas sem erro; retransmissor 100 de 100, mediana 86 ms, 95 % abaixo de 95 ms; canal
direto 300 de 300 nos dois modos, abriu em ~100 ms; as 4 configurações mediram. O ensaio prova que o kit funciona. Os
números não valem para a casa do dono (a câmera falsa não tem pessoa; a máquina não tem placa de vídeo).

**Achado de construção [medido]:** o serviço de salas que os jogos já usam (Supabase Realtime) funciona no Chromium 79
quando a página fala com ele **direto por WebSocket**, sem a biblioteca `supabase-js`. São ~40 linhas (`canal.js` do
kit). É o conserto mais barato para a pendência 19: os jogos não precisam trocar de serviço, só de jeito de falar com ele.

## 2. Achado novo: a biblioteca de leitura do corpo manda métricas ao Google

- [medido] Tanto a cópia que os jogos usam hoje (`kids/libs/mediapipe/`) quanto a 1.5.0 fazem um `POST` de ~90 bytes
  para `odml.pa.googleapis.com/v1/log` cerca de um minuto depois de começar a ler o corpo.
- [fonte] O aviso que acompanha o pacote 1.5.0 diz: a imagem fica no aparelho; a biblioteca envia ao Google métricas de
  desempenho e de uso; quem publica o app é responsável por obter o consentimento dos usuários.
- [medido] **Os seis jogos com câmera já barram esse envio**, sem saber: a regra de segurança de cada página
  (`connect-src`) não lista esse endereço. Conferido em Bagunçolândia, Dança na Sala, Purpurina, Vruuum, Peluqueria e
  Rabiscolândia. O kit faz o mesmo e conta quantas vezes barrou.
- **Consequência para o motor:** toda página que carregar o módulo `corpo`, `maos` ou `rosto` precisa de uma regra
  `connect-src` que não inclua esse endereço. Vira regra do motor e teste automático (pendência 28). Não foi medido o
  que vai dentro dos 90 bytes.

## 3. Guia prático da TV LG (o que muda no plano)

1. **A LG não promete o canal direto.** [fonte] Funcionário da LG no fórum oficial, em 07/Jan/2026: "WebRTC is only
   available on contracted partner apps". Relatos antigos falam de câmera e microfone; **ninguém testou só o canal de
   dados**. O relato do `Videollamada-LG-app` (rodada 2) continua sendo o único indício a favor. Por isso o
   retransmissor é o caminho garantido e o canal direto é bônus: o kit mede os dois.
2. **O descanso de tela não dá para desligar pela página.** [fonte] LG: só para com vídeo em tela cheia; desde o webOS 6
   não há opção; Wake Lock não é oferecido. Jogo parado na TV precisa de vídeo de fundo ou de movimento constante; isso
   entra no módulo `tv` (pendência 29).
3. **Página na TV é sempre 1920×1080**, mesmo em TV 4K. [fonte]
4. **Teclas** [fonte]: setas 37 a 40, OK 13, Voltar 461, vermelho/verde/amarelo/azul 403 a 406. No navegador, Voltar e
   as coloridas podem ser engolidas pelo próprio navegador; num app instalado, `disableBackHistoryAPI` entrega o Voltar.
5. **Certificados** [fonte]: webOS 6 aceita TLS 1.2 e 1.3 e o Let's Encrypt. Relógio errado da TV quebra tudo.
6. **Olhar o console da TV pelo computador** só funciona em app instalado em modo desenvolvedor (`TV:9998`); o navegador
   da TV não é inspecionável sem root. Por isso o kit mostra tudo na tela e manda o relatório ao celular.
7. **"App hospedado"** (um app mínimo que só redireciona para o endereço do site) é o caminho que a própria LG indica
   para página externa em app. É a forma futura de ter ícone na TV sem loja.
8. **Processador da TV:** fórum russo da LG diz Realtek K7Lp (4 núcleos Cortex-A55 a 1,3 GHz) para a linha UP77 de 2021.
   [2ª mão] A placa de vídeo o kit anota.
9. **Samsung 2021/2022:** ~~a tabela oficial parece dizer "WebRTC: não"~~ **Corrigido em 24/Dez/2026 (rodada 4, seção 5):**
   olhada em captura de tela, a tabela diz WebRTC "Yes" para 2020 a 2026. O retransmissor continua sendo a base.

## 4. Correções à rodada 2

| Onde | Estava | Correto |
|---|---|---|
| Lei, ECA Digital | "o decreto presume que jogo é acessado por criança" | **Não há presunção.** O Decreto 12.880, de 18/Mar/2026, usa "acesso provável" como condição, definida na Lei 15.211 (art. 1º, parágrafo único: três critérios). Para um jogo infantil a condição vale de qualquer modo. [fonte] |
| Lei, verificação de idade | não dizia | Guia da ANPD (versão 3, 09/Dez/2026, p. 43): serviço de **baixo risco não precisa aferir idade**. Jogo sem caixa de recompensa também é dispensado (p. 36). Prazo de adaptação: 17/Mar/2027. [fonte] |
| Lei, art. 22 | "proíbe análise emocional" | Proíbe perfilamento, análise emocional e realidade aumentada **para direcionar publicidade**, não em geral. Art. 26 proíbe criar perfil comportamental de criança. [fonte] |
| ANPD, Paraná | sem data | Despacho Decisório 2/2026/SFI, assinado em 04/Ago/2026: suspensão imediata do tratamento de biometria de alunos. Medida preventiva. Não existe ainda regra final da ANPD sobre biometria. [fonte] |
| BadBox | "mais de 1,5 milhão" | 1,5 milhão até maio/2025 e 1,8 milhão em julho/2025, segundo a Anatel **via imprensa**; a nota oficial não abriu (bloqueio do site). "Desligue e substitua" é fala de um superintendente. [2ª mão] |
| BTV | "está na lista da Anatel" | Apreensão de "diversos modelos de BTV" (PF e Anatel, 29/Jul/2025) e "não homologada" vêm só da imprensa. Nenhuma lista oficial foi aberta. A recomendação de tirá-la do projeto continua. [2ª mão] |
| Stick Xiaomi | "homologado" | **Não confirmado.** Os códigos de homologação nas lojas se contradizem. Antes de comprar, conferir o código da etiqueta na consulta da Anatel. |
| Espelhamento | "Screencast dissected" | O artigo é "Toward an Adaptive Screencast Platform" (ACM TOMM). Números lidos de uma figura, com aparelhos de 2014. Há mais um dado: Splashtop 78 ms. |
| Patentes | pedido US20220138966A1 | Foi **concedida** como US11450010B2 (Nex Team, validade estimada 2041). A da Microsoft (US9174084B2) vai até 2033. **Nenhuma tem pedido no Brasil.** Patente vale só no país onde foi concedida (OMPI). Não é parecer jurídico; oferecer o app nos EUA muda o quadro. |
| Nex Playground | "retenção 10× maior na TV" | A frase era sobre o app antigo (celular ligado à TV contra celular sozinho), não sobre o console. |
| Google Cast | "chega a Samsung de 2023 a 2025" | Oficial só para "modelos selecionados" de 2026. LG: de 2024 em diante. Nada para TVs de 2021. |
| Chrome e rede local | certo | Confirmado: aviso de permissão desde o Chrome 142, WebSocket desde o 147; WebRTC ainda sem data. |
| IA | certo | Confirmados o PushupBench (42,1 %) e os termos do Gemini (proibido em serviço para menores de 18; no plano grátis, pessoas podem ler o conteúdo). |
| Saúde | certo | SBP (13/Ago/2024): menos de 2 anos, evitar; 2 a 5, até 1 h por dia; 6 a 10, 1 a 2 h; 11 a 18, 2 a 3 h. OMS confirmada. |

## 5. O que continua sem resposta (e quem responde)

| Dúvida | Quem responde |
|---|---|
| A TV do dono abre o canal direto? desenha a 60? que teclas entrega? | o kit, passo 1 e 2 do roteiro |
| Leitura do corpo no S24: quantas por segundo, placa de vídeo ou processador, 1.5.0 melhor que a antiga? | o kit, botão 3 |
| O S24 esquenta em 5 minutos? | o kit, botão 4 |
| Atraso do toque até a TV | filmagem com "Piscar a TV" |
| O navegador da TV é mesmo Chromium 79 (há um relato de 87)? | primeira linha do resultado do kit |
| Tempo até o descanso de tela | o kit anota; ou o dono cronometra |
| O que vai nos 90 bytes de métricas | respondido na rodada 4, seção 4 |
| Tabela de WebRTC da Samsung | respondido na rodada 4, seção 5 |

## 6. Fontes desta rodada

- LG, fórum oficial: `forum.webostv.developer.lge.com/t/inquiry-regarding-webrtc-support-on-webos-tv/28059`, `/t/webrtc-support-in-webos-tv/2306`, `/t/keep-screen-on-prevent-screensaver-blackout/740`
- LG, documentação: `webostv.developer.lge.com/develop/` → `specifications/web-api-and-web-engine`, `specifications/tls`, `specifications/app-resolution`, `guides/magic-remote`, `guides/screensaver`, `references/appinfo-json`, `getting-started/web-app-types`, `getting-started/app-debugging`
- webOS Homebrew: `webosbrew.org/develop/guides/inspect-web-app/`, `webosbrew.org/rooting/`
- Samsung: `developer.samsung.com/smarttv/develop/specifications/web-engine-specifications.html`
- Planalto: Lei 15.211/2025 e Decreto 12.880/2026 · ANPD: guia de aferição de idade (dez/2026), Despacho Decisório 2/2026/SFI, agenda regulatória
- Imprensa: Teletime e Canaltech (12/Ago/2025), Tela Viva (29/Jul/2025), TechTudo (30/Jul/2026)
- Google Patents: US9174084B2, US11450010B2 · OMPI: perguntas frequentes sobre patentes
- MediaPipe: notas de versão no GitHub e aviso de privacidade do pacote `@mediapipe/tasks-vision` 1.5.0
- Chrome: `developer.chrome.com/blog/local-network-access`, `developer.chrome.com/blog/chrome-147-beta`
- SBP, Manual de Orientação nº 163 · OMS, notas de 24/Abr/2019 e 25/Nov/2020
- arXiv 2604.23407 (PushupBench) · The Game Business, 18/Dez/2025 (Nex) · Ubisoft, 28/Out/2025
