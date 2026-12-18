// BORA Explorar a Irlanda — checkout, verificação na Stripe e entrega do PDF.
//
// Regra de ouro: o PDF só sai depois que ESTE servidor pergunta à própria Stripe
// (com a chave secreta) e a Stripe responde que o pagamento deste guia foi
// recebido, não foi reembolsado e não está em disputa. Nada que venha do
// navegador do comprador é aceito como prova de pagamento.

import {createHash, createHmac, timingSafeEqual, createDecipheriv} from 'node:crypto';

export const PRODUTO = 'guia-bora-explorar-irlanda-2027';
const STRIPE = 'https://api.stripe.com/v1';
const PASSO = 4 * 1024 * 1024;            // 4 MB por parte (resposta da Netlify tem limite de 6 MB)
const TICKET_MIN = 15;                    // validade do ticket de download, em minutos
const SESSAO = /^cs_(test|live)_[A-Za-z0-9]{12,240}$/;

const json = (status, body) => new Response(JSON.stringify(body), {
  status, headers: {'Content-Type': 'application/json', 'Cache-Control': 'no-store'}
});
const b64url = v => Buffer.from(v).toString('base64url');

function config(env) {
  const chave = env('STRIPE_SECRET_KEY') || '';
  // Segredo dos tickets: GUIA_TICKET_SECRET, ou derivado da chave secreta da Stripe.
  const segredo = env('GUIA_TICKET_SECRET') || (chave ? createHmac('sha256', chave).update('bora-guia-ticket-v1').digest('base64url') : '');
  const producao = env('CONTEXT') === 'production';
  const preco = Number(env('GUIA_PRECO_CENTAVOS') || 1990);
  const dias = Number(env('GUIA_JANELA_DIAS') || 30);
  const site = (env('URL') || '').replace(/\/$/, '');
  if (!/^(sk|rk)_(live|test)_/.test(chave)) throw Error('STRIPE_SECRET_KEY ausente ou inválida');
  if (segredo.length < 32) throw Error('GUIA_TICKET_SECRET precisa ter 32+ caracteres');
  // Chave de teste em produção = qualquer um pagaria com cartão de teste 4242. Bloqueado.
  if (producao && !/^(sk|rk)_live_/.test(chave)) throw Error('Produção exige chave live da Stripe');
  if (!Number.isSafeInteger(preco) || preco < 100) throw Error('GUIA_PRECO_CENTAVOS inválido');
  if (!/^https:\/\//.test(site) && producao) throw Error('URL do site ausente');
  return {chave, segredo, producao, preco, dias, site: site || 'http://localhost:8888', live: /_live_/.test(chave)};
}

async function stripe(cfg, doFetch, caminho, form) {
  const r = await doFetch(STRIPE + caminho, {
    method: form ? 'POST' : 'GET',
    headers: {Authorization: 'Bearer ' + cfg.chave, ...(form && {'Content-Type': 'application/x-www-form-urlencoded'})},
    body: form ? new URLSearchParams(form).toString() : undefined,
    signal: AbortSignal.timeout(15000)
  });
  const dados = await r.json().catch(() => ({}));
  return {ok: r.ok, status: r.status, dados};
}

// ---------- ticket assinado (HMAC) ----------
function assinar(cfg, sid, agora) {
  const corpo = b64url(JSON.stringify({sid, exp: agora + TICKET_MIN * 60}));
  return corpo + '.' + createHmac('sha256', cfg.segredo).update(corpo).digest('base64url');
}
function conferirTicket(cfg, ticket, agora) {
  if (typeof ticket !== 'string' || ticket.length > 600) return null;
  const [corpo, sig, sobra] = ticket.split('.');
  if (!corpo || !sig || sobra !== undefined) return null;
  const esperado = createHmac('sha256', cfg.segredo).update(corpo).digest();
  const recebido = Buffer.from(sig, 'base64url');
  if (recebido.length !== esperado.length || !timingSafeEqual(recebido, esperado)) return null;
  try {
    const {sid, exp} = JSON.parse(Buffer.from(corpo, 'base64url').toString());
    if (!SESSAO.test(sid) || !Number.isSafeInteger(exp) || exp < agora) return null;
    return sid;
  } catch { return null; }
}

// ---------- a verificação que importa ----------
// Devolve {estado:'paid'|'pending'|'expired'|'negado'|'prazo'}
export async function julgarSessao(cfg, doFetch, sid, agora) {
  const r = await stripe(cfg, doFetch, '/checkout/sessions/' + encodeURIComponent(sid) +
    '?expand[]=payment_intent.latest_charge');
  if (!r.ok) return {estado: 'negado', motivo: 'stripe ' + r.status};
  const s = r.dados;

  // 1. É mesmo uma compra DESTE guia, criada por ESTE servidor?
  if (s.object !== 'checkout.session' || s.id !== sid) return {estado: 'negado', motivo: 'objeto'};
  if (s.metadata?.produto !== PRODUTO) return {estado: 'negado', motivo: 'outro produto'};
  if (s.mode !== 'payment') return {estado: 'negado', motivo: 'modo'};
  if (s.livemode !== cfg.live) return {estado: 'negado', motivo: 'livemode'};
  if (s.currency !== 'eur' || s.amount_total !== cfg.preco) return {estado: 'negado', motivo: 'valor'};

  if (s.status === 'expired') return {estado: 'expired'};
  if (s.status === 'open') return {estado: 'pending'};
  if (s.status !== 'complete') return {estado: 'negado', motivo: 'status ' + s.status};
  if (s.payment_status === 'unpaid') return {estado: 'pending'};
  if (s.payment_status !== 'paid') return {estado: 'negado', motivo: 'payment_status ' + s.payment_status};

  // 2. O dinheiro entrou de fato, e continua lá?
  const pi = s.payment_intent;
  if (!pi || typeof pi !== 'object') return {estado: 'negado', motivo: 'sem payment_intent'};
  if (pi.status !== 'succeeded') return pi.status === 'processing' ? {estado: 'pending'} : {estado: 'negado', motivo: 'pi ' + pi.status};
  if (pi.livemode !== cfg.live || pi.currency !== 'eur' || pi.amount_received < cfg.preco) return {estado: 'negado', motivo: 'pi valor'};
  if (pi.metadata?.produto !== PRODUTO) return {estado: 'negado', motivo: 'pi produto'};
  const c = pi.latest_charge;
  if (!c || typeof c !== 'object') return {estado: 'negado', motivo: 'sem charge'};
  if (c.status !== 'succeeded' || c.paid !== true || c.captured !== true) return {estado: 'negado', motivo: 'charge'};
  if (c.refunded || c.amount_refunded > 0) return {estado: 'negado', motivo: 'reembolsado'};
  if (c.disputed) return {estado: 'negado', motivo: 'disputa'};
  if (c.outcome?.type && c.outcome.type !== 'authorized') return {estado: 'negado', motivo: 'outcome'};

  // 3. Janela de acesso ao link (o comprador salva o PDF; depois disso, suporte manual).
  if (cfg.dias > 0 && s.created + cfg.dias * 86400 < agora) return {estado: 'prazo'};
  return {estado: 'paid'};
}

// ---------- handler ----------
export async function tratar(req, deps) {
  const agora = Math.floor((deps.agora ?? Date.now()) / 1000);
  if (req.method !== 'POST') return json(405, {erro: 'método'});
  if (!(req.headers.get('content-type') || '').startsWith('application/json')) return json(415, {erro: 'tipo'});
  let cfg;
  try { cfg = config(deps.env); } catch (e) { console.error('[guia] config:', e.message); return json(503, {erro: 'indisponível'}); }

  let body;
  try {
    const txt = await req.text();
    if (txt.length > 2000) return json(413, {erro: 'grande'});
    body = JSON.parse(txt);
  } catch { return json(400, {erro: 'json'}); }
  if (!body || typeof body !== 'object') return json(400, {erro: 'json'});

  try {
    if (body.action === 'checkout') {
      // Preço, produto e endereços de retorno são definidos AQUI, nunca pelo navegador.
      const r = await stripe(cfg, deps.fetch, '/checkout/sessions', {
        'mode': 'payment',
        'line_items[0][quantity]': '1',
        'line_items[0][price_data][currency]': 'eur',
        'line_items[0][price_data][unit_amount]': String(cfg.preco),
        'line_items[0][price_data][product_data][name]': 'BORA Explorar a Irlanda — Guia digital 2027 (PDF)',
        'payment_method_types[0]': 'card',            // cartão, Apple Pay e Google Pay: confirmação imediata
        'allow_promotion_codes': 'false',
        'customer_creation': 'if_required',
        'locale': 'pt-BR',
        'metadata[produto]': PRODUTO,
        'payment_intent_data[metadata][produto]': PRODUTO,
        'payment_intent_data[description]': 'BORA Explorar a Irlanda — Guia digital 2027',
        'success_url': cfg.site + '/guia/#compra={CHECKOUT_SESSION_ID}',
        'cancel_url': cfg.site + '/guia/'
      });
      if (!r.ok || typeof r.dados.url !== 'string') { console.error('[guia] checkout falhou', r.status, r.dados?.error?.message); return json(502, {erro: 'checkout'}); }
      return json(200, {url: r.dados.url});
    }

    if (body.action === 'verify') {
      if (typeof body.id !== 'string' || !SESSAO.test(body.id)) return json(400, {erro: 'id'});
      const v = await julgarSessao(cfg, deps.fetch, body.id, agora);
      if (v.estado === 'pending') return json(200, {state: 'pending'});
      if (v.estado === 'expired') return json(200, {state: 'expired'});
      if (v.estado === 'prazo') return json(410, {erro: 'prazo'});
      if (v.estado !== 'paid') { console.warn('[guia] negado', body.id.slice(0, 16), v.motivo); return json(403, {erro: 'negado'}); }
      const pdf = await deps.pdf();
      const count = Math.ceil(pdf.bytes.length / PASSO);
      console.log('[guia] liberado', body.id.slice(0, 16));
      return json(200, {state: 'paid', ticket: assinar(cfg, body.id, agora), size: pdf.bytes.length, step: PASSO, count, hash: pdf.hash});
    }

    if (body.action === 'part') {
      const sid = conferirTicket(cfg, body.ticket, agora);
      if (!sid) return json(403, {erro: 'ticket'});
      const pdf = await deps.pdf();
      const count = Math.ceil(pdf.bytes.length / PASSO);
      if (!Number.isSafeInteger(body.i) || body.i < 0 || body.i >= count) return json(400, {erro: 'parte'});
      const pedaco = pdf.bytes.subarray(body.i * PASSO, Math.min(pdf.bytes.length, (body.i + 1) * PASSO));
      return new Response(pedaco, {status: 200, headers: {'Content-Type': 'application/octet-stream', 'Cache-Control': 'no-store, private'}});
    }
    return json(400, {erro: 'ação'});
  } catch (e) {
    console.error('[guia] erro', e?.message);
    return json(502, {erro: 'falha'});
  }
}

export function prepararPdf(bytes) {
  const buf = Buffer.isBuffer(bytes) ? bytes : Buffer.from(bytes);
  if (buf.length < 1000 || buf.subarray(0, 5).toString() !== '%PDF-') throw Error('PDF do guia inválido');
  return {bytes: buf, hash: createHash('sha256').update(buf).digest('hex')};
}

// Carrega o PDF criptografado publicado em /guia-dados/ (ilegível sem a chave)
// e decifra com GUIA_PDF_KEY. AES-256-GCM: chave errada ou arquivo adulterado = erro.
export async function carregarPdfCifrado(origem, chave, doFetch) {
  if (!chave) throw Error('GUIA_PDF_KEY ausente');
  const pegar = async nome => {
    const r = await doFetch(origem + '/guia-dados/' + nome, {signal: AbortSignal.timeout(20000)});
    if (!r.ok) throw Error('guia-dados/' + nome + ' HTTP ' + r.status);
    return Buffer.from(await r.arrayBuffer());
  };
  const partes = Number((await pegar('partes.txt')).toString());
  if (!Number.isSafeInteger(partes) || partes < 1 || partes > 99) throw Error('partes.txt inválido');
  const hashEsperado = (await pegar('guia-2027.sha256')).toString().trim();
  const blocos = await Promise.all(Array.from({length: partes}, (_, i) => pegar('guia-2027.enc.' + String(i + 1).padStart(2, '0'))));
  const enc = Buffer.concat(blocos);
  if (enc.subarray(0, 5).toString() !== 'BORA1') throw Error('cabeçalho inválido');
  const d = createDecipheriv('aes-256-gcm', Buffer.from(chave, 'base64url'), enc.subarray(5, 17));
  d.setAuthTag(enc.subarray(enc.length - 16));
  const pdf = prepararPdf(Buffer.concat([d.update(enc.subarray(17, enc.length - 16)), d.final()]));
  if (pdf.hash !== hashEsperado) throw Error('hash do PDF não confere');
  return pdf;
}
