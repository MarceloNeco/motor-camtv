/* PROPOSTA para o repositório kids (arquivo sala-rede.js). Não é código do motor e não é carregada por nada aqui.
   Troca a função abrirServidor por esta e apaga carregarLib, LIB, "eu", "sb" e "carregando".
   URL_SERVIDOR e CHAVE são as variáveis que o sala-rede.js já tem (o endereço e a chave pública ficam só lá).
   Medido em 24/Dez/2026: ver docs/RODADA-4-movimentos-salas-e-correcoes-2026-12-24.md, seção 3. */
  // Talks to the room server straight over its WebSocket protocol (Phoenix channels, "broadcast" event "m"),
  // without the supabase-js library: the library does not parse in the browser of 2021 TVs (Chromium 76/79).
  // Written in old JavaScript on purpose. One socket per room. A heartbeat every 25 s keeps it open.
  function abrirServidor(o, r) {
    return new Promise(function (ok, falha) {
      var topico = 'realtime:' + o.canal, ref = 0, ws = null, pronto = false, fechado = false, decidido = false, bate = null, limite = null;
      function cru(t, e, p) { try { ws.send(JSON.stringify({ topic: t, event: e, payload: p, ref: String(++ref) })); } catch (x) { /* closed: the game resends */ } }
      function encerrar() { clearInterval(bate); clearTimeout(limite); try { ws.onclose = null; ws.close(); } catch (x) { /* ok */ } }
      function desistir(motivo) { if (decidido) return; decidido = true; encerrar(); falha(new Error(motivo)); }
      function caiu() { clearInterval(bate); if (!decidido) { desistir('CHANNEL_ERROR'); return; } if (pronto && !fechado) { fechado = true; if (o.aoCair) { try { o.aoCair(); } catch (x) { /* ok */ } } } }
      try { ws = new WebSocket(URL_SERVIDOR.replace(/^http/, 'ws') + '/realtime/v1/websocket?apikey=' + CHAVE + '&vsn=1.0.0'); } catch (x) { falha(new Error('CHANNEL_ERROR')); return; }
      if (o.limite) limite = setTimeout(function () { desistir('TIMED_OUT'); }, o.limite);
      ws.onopen = function () {
        cru(topico, 'phx_join', { config: { broadcast: { self: false, ack: false }, presence: { key: '' }, postgres_changes: [] } });
        bate = setInterval(function () { cru('phoenix', 'heartbeat', {}); }, 25000);
      };
      ws.onmessage = function (ev) {
        var m; try { m = JSON.parse(ev.data); } catch (x) { return; }
        if (m.topic !== topico) return;
        if (m.event === 'broadcast' && m.payload && m.payload.event === 'm') { r(m.payload.payload); return; }
        if (m.event === 'phx_reply' && !decidido) {
          if (m.payload && m.payload.status === 'ok') {
            decidido = true; pronto = true; clearTimeout(limite);
            ok({ mandar: function (msg) { cru(topico, 'broadcast', { type: 'broadcast', event: 'm', payload: msg }); }, fechar: function () { fechado = true; cru(topico, 'phx_leave', {}); encerrar(); } });
          } else desistir('CHANNEL_ERROR');
          return;
        }
        if (m.event === 'phx_error' || m.event === 'phx_close') caiu();
      };
      ws.onerror = function () { /* onclose follows */ };
      ws.onclose = caiu;
    });
  }

