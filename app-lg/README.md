# Aplicativo SolverONE para TV LG (webOS)

Um aplicativo pequeno para a TV: abre um menu com os jogos e as páginas de TV da SolverONE, sem digitar endereço.
Navega com as setas do controle e OK. Escrito para o navegador das TVs de 2021 (Chromium 79).

- `fonte/` — o aplicativo (`appinfo.json`, `index.html`, ícones). A lista de jogos fica no topo do `index.html`.
- `br.com.solverone.tv_0.1.0_all.ipk` — o pacote pronto para instalar.

## Instalar (uma vez, pelo computador)

Do mesmo jeito que foi instalado o Free My TV: TV com o aplicativo **Developer Mode** aberto e ligado, e no
computador, com a ferramenta da LG:

    ares-install --device <nome-da-tv> br.com.solverone.tv_0.1.0_all.ipk

A passphrase da TV é digitada só no computador, nunca em conversa nem em arquivo.

## Refazer o pacote depois de mudar algo

    npx -p @webos-tools/cli ares-package fonte -o .

## Limites conhecidos

- Testado só em laboratório (menu e setas no Chromium 79). **Ainda não foi instalado numa TV de verdade.**
- Instalado em modo desenvolvedor, o aplicativo some quando a sessão do Developer Mode vence; é preciso renovar a
  sessão na TV. Para ficar permanente, só publicando na loja da LG.
- O botão "transmitir" (ícone do Google Cast) é outro recurso e não está aqui: ver `PENDENCIAS.md`.
