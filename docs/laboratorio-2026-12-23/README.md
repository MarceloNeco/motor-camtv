# Laboratório de 23/Dez/2026

Material dos testes citados na seção 2 do relatório `../RELATORIO-rodada-2-TV-rosto-gestos-espelhamento-2026-12-23.md`.
**Não é código do motor.** São páginas e roteiros de medição, guardados para qualquer pessoa repetir.

| Arquivo | O que faz |
|---|---|
| `varredura-de-funcoes.html` | lista o que o navegador entende (JavaScript, CSS, WebRTC, WebGL...). Abrir também na TV |
| `tv.html` | "lado da TV", escrito em JavaScript antigo: recebe pacotes de pose pelos dois canos e desenha 33 pontos |
| `celular.html` | "lado do celular": manda 300 pacotes de 237 bytes a 30 por segundo em cada cano e mede a ida e volta |
| `servidor.js` | servidor local de arquivos com um retransmissor WebSocket simples (precisa de `npm i ws`) |
| `abrir-no-chromium-antigo.js` | abre uma página num Chromium antigo e devolve erros e resultados |
| `teste-dos-canos.js`, `teste-das-paginas.js` | roteiros que rodaram os testes (precisam de `playwright`) |

Chromium usado: 79.0.3945.0 para Linux, instantâneo 706915 de
`https://commondatastorage.googleapis.com/chromium-browser-snapshots/Linux_x64/706915/chrome-linux.zip`.
É a mesma geração do navegador da LG de 2021, mas é versão de computador: o resultado na TV de verdade pode ser diferente.

Tudo roda em `127.0.0.1`. Nenhum endereço de casa, senha ou chave.
