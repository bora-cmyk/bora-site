(() => {
'use strict';
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const BD = window.BORA_DADOS || {}, SAIDAS = BD.saidas || [], CUPONS = BD.cupons || {}, PAGAR = BD.pagamento || {};
const INTERESSE = BD.interesse || ['wicklow', 'galway', 'belfast'];
const WA = '353834006254', SITE = 'https://bora.ie';
const SHEETS = 'https://script.google.com/macros/s/AKfycbz4G4szhnKGar0iN5-77bRHADnPboF2KJC339E3U-RZj8sALPTuysoMuMCUaKxokCru/exec';
const EMAIL = 'https://formsubmit.co/ajax/bora@bora.ie';
const D = {
  wicklow: { nome: 'Bora pra Wicklow', curto: 'Wicklow', preco: 55, rota: 'Powerscourt, Glendalough e as montanhas' },
  galway: { nome: 'Bora pra Galway', curto: 'Galway', preco: 75, rota: 'Cliffs of Moher, Poulnabrone e Galway' },
  belfast: { nome: 'Bora pra Belfast', curto: 'Belfast', preco: 89, rota: 'Calçada dos Gigantes, Dark Hedges e Belfast', ponte: 17 }
};
const MESES = 'janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'.split(' ');
const dia = d => { const [, m, x] = d.split('-').map(Number); return `${x} de ${MESES[m - 1]}`; };
const hoje = new Intl.DateTimeFormat('en-CA', { timeZone: 'Europe/Dublin' }).format(new Date());
const agora = () => new Date().toLocaleString('pt-BR', { timeZone: 'Europe/Dublin' });
const local = ['', 'localhost', '127.0.0.1'].includes(location.hostname);
const esc = s => String(s).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);
const wa = (msg, num = WA) => `https://wa.me/${num}?text=${encodeURIComponent(msg)}`;
const pixel = (ev, o) => { if (window.fbq && !local) fbq('track', ev, o); };
const IC = $('.zap svg')?.outerHTML || '';
const euro = n => '€' + n.toFixed(2).replace('.', ',');
const futuras = SAIDAS.filter(s => D[s.destino] && s.data >= hoje).sort((a, b) => a.data < b.data ? -1 : 1);

/* envio: email da Bora (FormSubmit) e planilha (Apps Script, sem pré-consulta de CORS) */
const planilha = o => fetch(SHEETS, { method: 'POST', mode: 'no-cors', keepalive: true, headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(o) }).catch(() => {});
const email = o => fetch(EMAIL, { method: 'POST', keepalive: true, headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(o) });

/* ---------- topo ---------- */
const topo = $('#nav'), foto = topo.classList.contains('sobre-foto'), abre = $('.abre');
let y0 = 0;
const menu = v => { topo.classList.toggle('aberto', v); abre.setAttribute('aria-expanded', v); abre.textContent = v ? 'Fechar' : 'Menu'; };
abre.addEventListener('click', () => menu(!topo.classList.contains('aberto')));
$('#navlinks').addEventListener('click', e => e.target.closest('a') && menu(false));
addEventListener('scroll', () => {
  const y = scrollY;
  if (foto) topo.classList.toggle('sobre-foto', y < innerHeight * .72);
  if (Math.abs(y - y0) > 6) { topo.classList.toggle('some', y > y0 && y > 160 && !topo.classList.contains('aberto')); y0 = y; }
}, { passive: true });

/* ---------- compartilhar ---------- */
$('[data-site]')?.addEventListener('click', e => {
  if (!navigator.share) return;
  e.preventDefault();
  const href = e.currentTarget.href;
  navigator.share({ title: 'Bora®', text: 'Tours pela Irlanda em português', url: SITE }).catch(er => { if (er.name !== 'AbortError') open(href, '_blank', 'noopener'); });
});

/* ---------- agenda ---------- */
const lista = $('#saidas');
if (lista) {
  const so = lista.dataset.so, meu = k => !so || k === so;
  const datas = futuras.filter(s => meu(s.destino)), sem = INTERESSE.filter(k => D[k] && meu(k) && !futuras.some(s => s.destino === k));
  if (datas.length || sem.length < (so ? 1 : 3)) {
    const linha = (k, estado, acao, texto) => `<li class="saida" data-destino="${k}"><h3><a href="/passeios/${k}/">${D[k].curto}</a></h3><p>${D[k].rota}</p><p class="estado">${estado}</p><div class="acoes">${acao}<a class="bt vazado" href="${esc(wa(texto, ''))}" target="_blank" rel="noopener">${IC}Indicar</a></div></li>`;
    lista.innerHTML = datas.map(s => {
      const d = D[s.destino], q = dia(s.data), fim = s.vagas <= 0;
      return linha(s.destino, `<time datetime="${esc(s.data)}"><b>${q}</b></time>${fim ? '<br>Esgotado' : s.vagas <= 8 ? `<br><span class="poucas">Últimas ${Number(s.vagas)} vagas</span>` : ''}`,
        fim ? `<a class="bt" href="${esc(wa(`Oi Bora! O ${d.nome} de ${q} está esgotado. Quero entrar na lista de espera e ser avisado se abrir vaga ou de novas datas 🔔`))}" target="_blank" rel="noopener">Entrar na espera</a>`
          : `<button class="bt" type="button" data-reserva="${s.destino}" data-data="${esc(s.data)}">Garantir vaga</button>`,
        `Bora pra ${d.curto} dia ${q}? 🇮🇪 Tour em português. Vamos juntos! ${SITE}/passeios/${s.destino}/`);
    }).join('') + sem.map(k => linha(k, 'Próxima data em definição', `<button class="bt" type="button" data-interesse="${k}">Quero ser avisado</button>`, `Olha esse passeio da Bora: ${D[k].nome} (${D[k].rota})! 🇮🇪 ${SITE}/passeios/${k}/`)).join('');
    if (datas.length) $('#agenda-txt').textContent = 'Escolha a data e garanta seu lugar com cartão. O voucher chega no seu email.';
    const f = $('#filtros'), quais = [...new Set(datas.map(s => s.destino))];
    if (f && quais.length > 1) {
      f.hidden = false;
      f.innerHTML = ['', ...Object.keys(D)].map(k => `<button type="button" data-f="${k}" aria-pressed="${!k}">${k ? D[k].curto : 'Todos'}</button>`).join('');
      f.addEventListener('click', e => {
        const b = e.target.closest('button'); if (!b) return;
        $$('button', f).forEach(x => x.setAttribute('aria-pressed', x === b));
        $$('.saida', lista).forEach(li => { li.hidden = !!b.dataset.f && li.dataset.destino !== b.dataset.f; li.style.display = li.hidden ? 'none' : ''; });
        window.ScrollTrigger?.refresh();
      });
    }
    if (datas.length) {
      const s = document.createElement('script'); s.type = 'application/ld+json';
      s.textContent = JSON.stringify({ '@context': 'https://schema.org', '@graph': datas.slice(0, 15).map(x => ({ '@type': 'Event', name: `${D[x.destino].nome}, ${dia(x.data)}`, startDate: x.data, eventStatus: 'https://schema.org/EventScheduled', eventAttendanceMode: 'https://schema.org/OfflineEventAttendanceMode', inLanguage: 'pt-BR', location: { '@type': 'Place', name: 'The Church Bar & Restaurant', address: 'Mary Street, Dublin 1, Ireland' }, description: `Passeio de 1 dia em português: ${D[x.destino].rota}.`, offers: { '@type': 'Offer', availability: x.vagas > 0 ? 'https://schema.org/InStock' : 'https://schema.org/SoldOut', url: `${SITE}/passeios/${x.destino}/` }, organizer: { '@id': SITE + '/#bora' } })) });
      document.head.append(s);
    }
  }
}
const pag = document.body.className.match(/p-(\w+)/)?.[1];
if (pag) pixel('ViewContent', { content_name: D[pag].nome, content_type: 'product', content_ids: [pag], content_category: 'Tour', value: D[pag].preco, currency: 'EUR' });

/* ---------- janelas ---------- */
const jan = $('#janela'), cx = $('#jan');
const mostra = html => { cx.innerHTML = html; if (!jan.open) jan.showModal(); jan.scrollTop = 0; };
$('.fecha', jan).addEventListener('click', () => jan.close());
jan.addEventListener('click', e => { if (e.target === jan) jan.close(); });
document.addEventListener('click', e => {
  const i = e.target.closest('[data-interesse]'), r = e.target.closest('[data-reserva]');
  if (i) interesse(i.dataset.interesse);
  if (r) reserva(r.dataset.reserva, r.dataset.data);
});
/* marca campos com problema, leva o foco ao primeiro e explica */
function falta(f, pares, aviso) {
  $$('[aria-invalid]', f).forEach(x => x.removeAttribute('aria-invalid'));
  const p = pares.find(([, ruim]) => ruim);
  aviso.classList.toggle('erro', !!p && f.id !== 'newsForm');
  aviso.textContent = p ? p[2] : '';
  if (p) { p[0].setAttribute('aria-invalid', 'true'); p[0].focus(); }
  return !!p;
}

function interesse(k) {
  const d = D[k];
  mostra(`<h2 id="jan-t">${d.curto}: me avise</h2><p>A data ainda está sendo definida. Deixe seu contato e a gente avisa você assim que abrir.</p>
  <form id="intForm" novalidate><label>Seu nome<input id="intNome" autocomplete="name" required></label><label>Seu email<input id="intEmail" type="email" autocomplete="email" required></label><label>WhatsApp (opcional)<input id="intTel" type="tel" autocomplete="tel" placeholder="+353"></label><button class="bt verde" type="submit">Quero ser avisado</button><p class="aviso" id="intMsg" role="status"></p></form>`);
  $('#intForm').addEventListener('submit', async e => {
    e.preventDefault();
    const f = e.target, n = $('#intNome'), m = $('#intEmail'), msg = $('#intMsg'), b = $('button', f);
    if (falta(f, [[n, !n.value.trim(), 'Escreva seu nome para a gente saber quem avisar.'], [m, !m.value.trim() || !m.checkValidity(), 'Confira o email. Ele precisa ter o formato nome@email.com.']], msg)) return;
    const nome = n.value.trim(), mail = m.value.trim(), tel = $('#intTel').value.trim();
    const zap = wa(`Oi Bora! Tenho interesse no ${d.nome}. Me avisa quando abrir? Nome: ${nome} | Email: ${mail}${tel ? ' | WhatsApp: ' + tel : ''}`);
    b.disabled = true; msg.textContent = 'Registrando seu interesse...';
    try {
      if (!local) {
        const r = await email({ _subject: '🌟 Novo interesse: ' + d.nome, tipo: 'Lista de interesse (sem data definida)', destino: d.nome, nome, email: mail, whatsapp: tel || '(não informado)', origem: 'Site bora.ie', data: agora() });
        if (!r.ok) throw 0;
        pixel('Lead', { content_name: d.nome, content_category: 'Interesse' });
        planilha({ tipo: 'Interesse: ' + d.nome, nome, email: mail, whatsapp: tel, destino: d.nome, data: '(sem data)', origem: 'Formulário de interesse bora.ie', timestamp: agora() });
      }
      mostra(`<h2 id="jan-t" tabindex="-1">Pronto, ${esc(nome.split(' ')[0])}!</h2><p>${local ? '[TESTE LOCAL] Nada foi enviado. ' : ''}Você está na lista de ${d.curto}. Quando a data abrir, a gente avisa no seu email.</p><p><a class="bt verde" href="${esc(zap)}" target="_blank" rel="noopener">${IC}Confirmar também no WhatsApp</a></p>`);
      $('#jan-t').focus();
    } catch {
      b.disabled = false;
      msg.innerHTML = `Não consegui enviar agora. <a href="${esc(zap)}" target="_blank" rel="noopener">Confirme pelo WhatsApp</a>.`;
    }
  });
}

function reserva(k, data) {
  const d = D[k], q = dia(data);
  let n = 1, cup = null;
  pixel('InitiateCheckout', { content_name: d.nome, content_ids: [k], content_type: 'product', value: d.preco, currency: 'EUR', num_items: 1 });
  mostra(`<h2 id="jan-t">${d.nome}</h2><p>${q}, com embarque de manhã em frente ao The Church, na Mary Street.</p>
  <form id="coForm" novalidate>
    <div role="group" aria-labelledby="q-t"><b id="q-t">Quantas pessoas?</b><div class="qtd"><button type="button" data-q="-1" aria-label="Menos uma pessoa">−</button><output id="coQtd" aria-live="polite">1</output><button type="button" data-q="1" aria-label="Mais uma pessoa">+</button></div></div>
    <label>Nome completo<input id="coNome" autocomplete="name" required></label>
    <label>Email para receber o voucher<input id="coEmail" type="email" autocomplete="email" required></label>
    <label>Confirme o email<input id="coEmail2" type="email" autocomplete="off" required></label>
    <label>WhatsApp<input id="coTel" type="tel" autocomplete="tel" placeholder="+353"></label>
    ${d.ponte ? `<label class="marca-op"><input type="checkbox" id="coPonte"><span><b>Travessia da ponte Carrick-a-Rede, mais €${d.ponte} por pessoa.</b> Ponte de corda sobre o mar. Opcional.</span></label>` : ''}
    <div class="cupom"><label>Cupom de desconto<input id="coCupom" autocomplete="off" autocapitalize="characters"></label><button class="bt" type="button" id="coAplica">Aplicar</button></div>
    <p class="aviso" id="cupMsg" role="status"></p>
    <div class="conta" id="coConta"></div>
    <label class="marca-op"><input type="checkbox" id="coAceite" required><span>Li e concordo com os <a href="/termos/" target="_blank">Termos e Condições</a> e a <a href="/cancelamento/" target="_blank">Política de Cancelamento</a> da Bora®, incluindo a política de não reembolso.</span></label>
    <button class="bt verde" type="submit">Pagar e garantir vaga</button>
    <p class="aviso" id="coMsg" role="status"></p><p>Pagamento em euros, com cartão, na página segura da Stripe.</p>
  </form>`);
  const f = $('#coForm'), ponte = () => !!$('#coPonte')?.checked;
  const soma = () => { const sub = d.preco * n, ex = ponte() ? d.ponte * n : 0, desc = cup ? sub * CUPONS[cup] : 0; return { sub, ex, desc, total: sub + ex - desc }; };
  const conta = () => {
    const c = soma();
    $('#coQtd').textContent = n;
    $('#coConta').innerHTML = `<div><span>${n} × ${d.nome}</span><span>${euro(c.sub)}</span></div>${c.ex ? `<div><span>${n} × ponte Carrick-a-Rede</span><span>${euro(c.ex)}</span></div>` : ''}${c.desc ? `<div><span>Desconto (${cup})</span><span>−${euro(c.desc)}</span></div>` : ''}<div class="total"><span>Total</span><span>${euro(c.total)}</span></div>`;
  };
  const cupom = () => {
    const v = $('#coCupom').value.trim().toUpperCase(), ok = Object.hasOwn(CUPONS, v), m = $('#cupMsg');
    cup = ok ? v : null; m.classList.toggle('erro', !ok && !!v);
    m.textContent = ok ? `Cupom ${v} aplicado: ${Math.round(CUPONS[v] * 100)}% de desconto.` : v ? 'Esse cupom não existe. Confira o código.' : '';
    conta();
  };
  f.addEventListener('click', e => { const b = e.target.closest('[data-q]'); if (b) { n = Math.max(1, Math.min(20, n + Number(b.dataset.q))); conta(); } });
  $('#coPonte')?.addEventListener('change', conta);
  $('#coAplica').addEventListener('click', cupom);
  $('#coCupom').addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); cupom(); } });
  conta();
  f.addEventListener('submit', e => {
    e.preventDefault();
    const a = $('#coNome'), m = $('#coEmail'), m2 = $('#coEmail2'), ac = $('#coAceite');
    if (falta(f, [[a, !a.value.trim(), 'Escreva o nome completo.'], [m, !m.value.trim() || !m.checkValidity(), 'Confira o email. O voucher vai para ele.'], [m2, m.value.trim() !== m2.value.trim(), 'Os dois emails precisam ser iguais.'], [ac, !ac.checked, 'Para continuar, marque que leu e concorda com os termos.']], $('#coMsg'))) return;
    const nome = a.value.trim(), mail = m.value.trim(), tel = $('#coTel').value.trim(), c = soma(), pt = ponte(), total = '€' + c.total.toFixed(2);
    if (!local) {
      const o = { destino: d.nome, data: q, passageiro_nome: nome, passageiro_email: mail, passageiro_whatsapp: tel || '(não informado)', quantidade: n + 'p' + (pt ? ' +ponte Carrick-a-Rede' : ''), valor_total: total, cupom: cup || '(nenhum)', origem: 'Checkout bora.ie', timestamp: agora() };
      planilha({ tipo: 'Reserva (checkout)', ...o });
      email({ _subject: `🚌 Nova tentativa de reserva: ${d.nome} (${q})`, ...o }).catch(() => {});
      pixel('AddPaymentInfo', { content_name: d.nome, content_ids: [k], content_type: 'product', value: c.total, currency: 'EUR', num_items: n });
    }
    /* A Stripe só aceita letras, números, traço e sublinhado nesta referência */
    const ref = `${k}_${data}_${n}p${pt ? '_ponte' : ''}${cup ? '_' + cup : ''}_${Date.now().toString(36)}`;
    const u = PAGAR[k] ? `${PAGAR[k]}?prefilled_email=${encodeURIComponent(mail)}&client_reference_id=${ref}`
      : wa(`Olá Bora! Quero reservar:\n\n🚌 ${d.nome}\n📅 ${q}\n👥 ${n} pessoa(s)${pt ? '\n➕ Com a ponte Carrick-a-Rede' : ''}\n\nNome: ${nome}\nEmail: ${mail}\nWhatsApp: ${tel}\n\nComo faço pra pagar e garantir a vaga?`);
    open(u, '_blank', 'noopener');
    $('#coMsg').innerHTML = `A página de pagamento abriu em outra aba. Não abriu? <a href="${esc(u)}" target="_blank" rel="noopener">Abrir agora</a>.`;
  });
}

/* ---------- newsletter ---------- */
$('#newsForm')?.addEventListener('submit', async e => {
  e.preventDefault();
  const f = e.target, m = $('#newsEmail'), ok = $('#newsOk'), b = $('button', f);
  if (falta(f, [[m, !m.value.trim() || !m.checkValidity(), 'Confira o email. Ele precisa ter o formato nome@email.com.']], ok)) return;
  const nome = $('#newsNome').value.trim(), mail = m.value.trim();
  b.disabled = true; ok.textContent = 'Entrando na lista...';
  try {
    if (!local) {
      const r = await email({ _subject: '📬 Novo inscrito na Newsletter Bora®', nome: nome || '(não informado)', email: mail, origem: 'Newsletter do site bora.ie', data: agora() });
      if (!r.ok) throw 0;
      pixel('Lead', { content_name: 'Newsletter', content_category: 'Email' });
      planilha({ tipo: 'Newsletter', nome: nome || '(não informado)', email: mail, whatsapp: '', destino: '', data: '', origem: 'Newsletter bora.ie', timestamp: agora() });
    }
    ok.textContent = `${local ? '[TESTE LOCAL] Nada foi enviado. ' : ''}${nome ? nome.split(' ')[0] + ', você' : 'Você'} está na lista da Bora®. As próximas datas chegam primeiro no seu email.`;
    f.reset();
  } catch {
    ok.innerHTML = `Não consegui enviar agora. <a href="${esc(wa('Oi Bora! Quero entrar na lista de novidades. Meu email: ' + mail))}" target="_blank" rel="noopener">Entre na lista pelo WhatsApp</a>.`;
  }
  b.disabled = false;
});

/* ---------- movimento ---------- */
const temGsap = window.gsap && window.ScrollTrigger;
if (temGsap) gsap.registerPlugin(ScrollTrigger);
const calmo = matchMedia('(prefers-reduced-motion: reduce)');
const move = temGsap && !calmo.matches;
document.documentElement.classList.toggle('move', move);
calmo.addEventListener('change', () => location.reload());

/* ilha: a lista e a rota andam juntas */
const ilha = $('#mapa');
if (ilha) {
  const its = $$('.lista li', ilha), rot = $$('.trajeto', ilha), palco = $('.palco', ilha);
  const larga = matchMedia('(min-width:1000px) and (min-height:600px)');
  let atual = -1;
  const desenha = (i, p) => rot.forEach((g, j) => {
    const v = j < i ? 1 : j === i ? p : 0;
    g.classList.toggle('vivo', v > .002);
    $$('.sb,.ln', g).forEach(x => { x.style.strokeDashoffset = 1 - v; if (x.classList.contains('ln')) x.style.opacity = j === i ? 1 : v ? .55 : 0; });
  });
  const ativa = i => {
    if (i === atual) return;
    const antes = move && atual >= 0 ? its.map(l => l.getBoundingClientRect().top - ilha.getBoundingClientRect().top) : null;
    atual = i;
    its.forEach((l, j) => { l.classList.toggle('ativo', j === i); $('button', l).setAttribute('aria-expanded', j === i); });
    if (antes) its.forEach((l, j) => {
      const dy = antes[j] - (l.getBoundingClientRect().top - ilha.getBoundingClientRect().top);
      l.getAnimations().forEach(a => a.cancel());
      if (Math.abs(dy) > 1) l.animate([{ transform: `translateY(${dy}px)` }, { transform: 'none' }], { duration: 300, easing: 'cubic-bezier(.77,0,.175,1)' });
      if (j === i) $('.corpo', l).animate([{ opacity: 0 }, { opacity: 1 }], { duration: 260, delay: 80, fill: 'backwards' });
    });
  };
  const est = { p: 1 };
  const traca = i => {
    ativa(i);
    if (!move) return desenha(i, 1);
    gsap.killTweensOf(est); est.p = 0;
    gsap.to(est, { p: 1, duration: 1.4, ease: 'power2.inOut', onUpdate: () => desenha(i, est.p) });
  };
  let st;
  if (move && larga.matches) {
    st = ScrollTrigger.create({ trigger: ilha, start: 'top top', end: 'bottom bottom', onUpdate: s => passo(s.progress), onRefresh: s => passo(s.progress) });
  }
  function passo(p) { const t = Math.min(2.999, p * 3), i = Math.floor(t); ativa(i); desenha(i, Math.min(1, (t - i) / .72)); }
  if (st) passo(st.progress);
  else {
    ativa(1); desenha(1, move ? 0 : 1); rot[0].classList.remove('vivo');
    if (move) ScrollTrigger.create({ trigger: $('.mapa'), start: 'top 60%', once: true, onEnter: () => traca(atual) });
  }
  larga.addEventListener('change', () => { if (move) location.reload(); });
  its.forEach((l, i) => $('button', l).addEventListener('click', () => {
    if (st) scrollTo({ top: st.start + (st.end - st.start) * (i + .8) / 3, behavior: 'smooth' }); else traca(i);
  }));
}

/* roteiro: o ônibus acompanha a leitura */
const rota = $('.rota');
if (rota && move) {
  const its = $$('.dia li', rota), vs = $$('.chao svg', rota).map((s, i) => ({ s, k: i ? 'm' : 'd', ln: $('.ln', s), sb: $('.sb', s), bus: $('.onibus', s), g: $$('g', s), L: 0 }));
  let tops = [];
  const mede = () => { tops = its.map(l => l.getBoundingClientRect().top + scrollY); };
  const anda = () => {
    const v = vs.find(x => getComputedStyle(x.s).display !== 'none'); if (!v) return;
    const cel = v.k === 'm', foco = scrollY + (cel && v.s.clientWidth > innerWidth * .9 ? innerHeight * .74 : innerHeight * .56);
    let i = 0; while (i < its.length - 1 && foco >= tops[i + 1]) i++;
    const a = Number(its[i].dataset[v.k]), b = Number(its[Math.min(i + 1, its.length - 1)].dataset[v.k]);
    const t = i === its.length - 1 ? 0 : Math.max(0, Math.min(1, (foco - tops[i]) / (tops[i + 1] - tops[i])));
    /* chega à parada quando o texto dela chega ao foco, e fica um pouco parado antes de seguir */
    const p = a + (b - a) * Math.max(0, (t - .3) / .7);
    v.L ||= v.ln.getTotalLength();
    const c = v.ln.getPointAtLength(p * v.L);
    v.ln.style.strokeDashoffset = v.sb.style.strokeDashoffset = 1 - p;
    v.bus.setAttribute('cx', c.x); v.bus.setAttribute('cy', c.y);
    v.g.forEach(g => g.classList.toggle('on', p >= Number(g.dataset.f) - .004));
    its.forEach((l, j) => l.classList.toggle('on', j === i));
  };
  ScrollTrigger.create({ trigger: rota, start: 'top bottom', end: 'bottom top', onUpdate: anda, onRefresh: () => { mede(); anda(); } });
  mede(); anda();
}

if (move) {
  const liga = (alvo, de, para, tr, ini = 'top bottom', fim = 'bottom top') => $(alvo) && gsap.fromTo(alvo, de, { ...para, ease: 'none', scrollTrigger: { trigger: tr, start: ini, end: fim, scrub: true } });
  /* o título desce por trás do penhasco */
  liga('.abre-site h1', { yPercent: 0 }, { yPercent: 46 }, '.abre-site', 'top top');
  liga('.abre-site .fundo', { yPercent: 0 }, { yPercent: 5 }, '.abre-site', 'top top');
  liga('.abre-site .frente', { yPercent: 0 }, { yPercent: 5 }, '.abre-site', 'top top');
  liga('.capa>img', { scale: 1 }, { scale: 1.1 }, '.capa', 'top top');
  liga('.hedges>img', { scale: 1.22 }, { scale: 1 }, '.hedges');
  /* eles saltam enquanto a seção sobe */
  liga('.pulo', { yPercent: 16 }, { yPercent: innerWidth > 820 ? -16 : 0 }, '.gente', 'top 80%', 'center 45%');
  document.fonts?.ready.then(() => ScrollTrigger.refresh());
}
})();
