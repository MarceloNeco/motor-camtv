# Prompt para começar o jogo 3D controlado pelo corpo

Colar numa conversa nova. Escrito em 28/Dez/2026, depois do protótipo "Inclina!" e da primeira medição num celular.

---

Quero construir um jogo de descida em 3D (esqui, snowboard ou skate, com vários cenários) controlado pelo corpo, pela
câmera da frente do celular. Sou o dono da SolverONE e não sou desenvolvedor: fale comigo em português simples, passo a
passo, e me faça uma pergunta de cada vez.

**Antes de escrever código, leia:**

1. `MarceloNeco/motor-camtv`: `CLAUDE.md`, `ARQUITETURA.md`, `PENDENCIAS.md` e
   `docs/RODADA-5-jogo-com-o-corpo-numa-tela-so-2026-12-28.md` (e a rodada 4, para os limites de pulo e agachamento).
2. `MarceloNeco/FeatureTesting`, pasta `camtv-inclina/`: é o protótipo que já funciona. O `jogo.js` tem a leitura do
   corpo pronta (câmera, calibração, trava de leitura inválida, inclinar, pular, agachar, medição guiada). **Reaproveite
   essa parte como está; não reescreva.** O motor de câmera ainda não tem código próprio: esse arquivo é a referência.
3. `MarceloNeco/motor-pixel`: o motor gráfico da plataforma. Diga o que ele já oferece para 3D e o que falta.
4. As diretrizes gerais da plataforma (skill `diretrizes-gerais-apps`).

**O que já foi medido num celular de verdade (Android, Chrome):** 19 leituras por segundo; parado, o tronco balança 0,8°;
inclinação confortável de 13° para um lado e 18° para o outro; limites em uso: folga 3°, direção cheia 13°. Pulo e
agachamento ainda não foram confirmados em celular: comece o jogo **só com inclinar** e ligue os outros depois de medir.

**Método, em três camadas, cada uma com o meu "pode" antes da próxima:**

- **Camada 1, caixa cinza.** Three.js com formas simples (cubos, cones, plano inclinado), sem textura e sem enfeite. O
  objetivo é acertar a câmera do jogo, a velocidade, a largura da pista, a posição dos obstáculos e a sensação de
  controlar com o corpo. Tem que rodar a 30 quadros por segundo no celular **junto** com a leitura do corpo. Meça e me
  mostre o número.
- **Camada 2, regra do jogo.** Pontos, obstáculos, dificuldade crescente, partida de 45 a 60 segundos, fim e recorde.
  Ainda em caixa cinza.
- **Camada 3, visual.** Só agora entram os modelos, materiais, cenários e efeitos, pelo Motor PIXEL. Um cenário por vez.

**Regras que não mudam:**

- Um aparelho só (celular lê o corpo e desenha). TV fica para depois; não quebre esse caminho.
- A imagem da câmera nunca é gravada nem sai do aparelho. Nenhuma conexão para fora do site.
- Three.js e modelos copiados para dentro do repositório, sem CDN. Sem etapa de build.
- Plano B obrigatório: jogar com o dedo e com o teclado, e aviso claro se a câmera for negada.
- Nenhuma senha, chave ou token em código, arquivo ou chat.
- Não crie repositório sem a minha permissão. Comece como protótipo no `FeatureTesting`, numa pasta nova, e me pergunte
  onde o jogo vai morar quando estiver bom.
- Teste em laboratório antes de me entregar e diga sempre o que **não** foi testado.
- A cada entrega: o endereço para eu abrir no celular e o que testar em 5 minutos.

**Primeira resposta que eu espero:** o que você encontrou nos três repositórios, o que o Motor PIXEL já resolve e o que
falta, e o plano da camada 1 em poucos passos. Depois, uma pergunta só.
