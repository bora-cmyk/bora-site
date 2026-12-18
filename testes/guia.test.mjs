// node --test testes/   — simula a Stripe e tenta burlar a liberação do PDF.
import test from 'node:test';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {tratar, prepararPdf, PRODUTO} from '../netlify/functions/guia/nucleo.mjs';

const AGORA = Date.UTC(2026, 11, 18, 20, 0, 0);
const SID = 'cs_live_a1B2c3D4e5F6g7H8i9J0kLmNoPqRs';
const PDF = prepararPdf(Buffer.concat([Buffer.from('%PDF-1.7\n'), Buffer.alloc(9 * 1024 * 1024 + 123, 7)]));
const ENV_OK = {STRIPE_SECRET_KEY: 'rk_live_xxx', GUIA_TICKET_SECRET: 'x'.repeat(48), CONTEXT: 'production', URL: 'https://bora.ie'};

function sessaoPaga(m = {}) {
  const s = {
    object: 'checkout.session', id: SID, livemode: true, mode: 'payment', currency: 'eur', amount_total: 1990,
    status: 'complete', payment_status: 'paid', created: AGORA / 1000 - 600, metadata: {produto: PRODUTO},
    payment_intent: {status: 'succeeded', livemode: true, currency: 'eur', amount_received: 1990, metadata: {produto: PRODUTO},
      latest_charge: {status: 'succeeded', paid: true, captured: true, refunded: false, amount_refunded: 0, disputed: false, outcome: {type: 'authorized'}}}
  };
  m.s?.(s); return s;
}
function deps({sessao, env = ENV_OK, status = 200, log} = {}) {
  return {
    agora: AGORA, env: k => env[k], pdf: async () => PDF,
    fetch: async (url, init) => {
      log?.push({url, init});
      if (init.method === 'POST') return new Response(JSON.stringify({url: 'https://checkout.stripe.com/c/pay/' + SID}), {status});
      return new Response(JSON.stringify(sessao ?? {error: {message: 'No such checkout.session'}}), {status: sessao ? status : 404});
    }
  };
}
const req = (body, extra = {}) => new Request('https://bora.ie/.netlify/functions/guia', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(body), ...extra});
const verify = async (d, id = SID) => { const r = await tratar(req({action: 'verify', id}), d); return {status: r.status, body: await r.json()}; };

test('compra legítima: libera, entrega todas as partes e o hash confere', async () => {
  const d = deps({sessao: sessaoPaga()});
  const v = await verify(d);
  assert.equal(v.status, 200); assert.equal(v.body.state, 'paid');
  assert.equal(v.body.size, PDF.bytes.length); assert.equal(v.body.count, Math.ceil(v.body.size / v.body.step));
  const partes = [];
  for (let i = 0; i < v.body.count; i++) {
    const r = await tratar(req({action: 'part', ticket: v.body.ticket, i}), d);
    assert.equal(r.status, 200); partes.push(Buffer.from(await r.arrayBuffer()));
  }
  const tudo = Buffer.concat(partes);
  assert.equal(createHash('sha256').update(tudo).digest('hex'), v.body.hash);
  assert.ok(tudo.equals(PDF.bytes));
});

const NEGAR = {
  'checkout aberto/abandonado (não pagou)':       [s => { s.status = 'open'; s.payment_status = 'unpaid'; }, 'pending'],
  'checkout expirado':                            [s => { s.status = 'expired'; s.payment_status = 'unpaid'; }, 'expired'],
  'concluído mas ainda não pago':                 [s => { s.payment_status = 'unpaid'; }, 'pending'],
  'pago com cupom 100% (no_payment_required)':    [s => { s.payment_status = 'no_payment_required'; }, 403],
  'sessão de OUTRO produto (link de tour)':       [s => { s.metadata = {}; }, 403],
  'metadata falsa só no payment intent':          [s => { s.payment_intent.metadata = {}; }, 403],
  'valor diferente de €19,90':                    [s => { s.amount_total = 1; }, 403],
  'moeda diferente':                              [s => { s.currency = 'brl'; }, 403],
  'sessão em modo teste com chave live':          [s => { s.livemode = false; }, 403],
  'assinatura (subscription), não pagamento':     [s => { s.mode = 'subscription'; }, 403],
  'payment intent não concluído':                 [s => { s.payment_intent.status = 'requires_payment_method'; }, 403],
  'payment intent ainda processando':             [s => { s.payment_intent.status = 'processing'; }, 'pending'],
  'recebido menos que o preço':                   [s => { s.payment_intent.amount_received = 100; }, 403],
  'cobrança falhou':                              [s => { s.payment_intent.latest_charge.status = 'failed'; s.payment_intent.latest_charge.paid = false; }, 403],
  'cobrança só autorizada, não capturada':        [s => { s.payment_intent.latest_charge.captured = false; }, 403],
  'reembolso total':                              [s => { s.payment_intent.latest_charge.refunded = true; s.payment_intent.latest_charge.amount_refunded = 1990; }, 403],
  'reembolso parcial':                            [s => { s.payment_intent.latest_charge.amount_refunded = 500; }, 403],
  'chargeback / disputa aberta':                  [s => { s.payment_intent.latest_charge.disputed = true; }, 403],
  'bloqueado pelo Radar':                         [s => { s.payment_intent.latest_charge.outcome.type = 'blocked'; }, 403],
  'sem payment intent expandido':                 [s => { s.payment_intent = 'pi_123'; }, 403],
  'ID da Stripe não bate com o pedido':           [s => { s.id = 'cs_live_outraSessaoQualquer123'; }, 403],
  'link usado depois do prazo de 30 dias':        [s => { s.created = AGORA / 1000 - 31 * 86400; }, 410]
};
for (const [nome, [mexer, esperado]] of Object.entries(NEGAR)) {
  test('NÃO libera: ' + nome, async () => {
    const v = await verify(deps({sessao: sessaoPaga({s: mexer})}));
    assert.equal(v.body.ticket, undefined, 'não pode haver ticket');
    if (typeof esperado === 'number') assert.equal(v.status, esperado);
    else { assert.equal(v.status, 200); assert.equal(v.body.state, esperado); }
  });
}

test('NÃO libera: sessão inexistente na Stripe', async () => {
  const v = await verify(deps({}), 'cs_live_inventadoPeloPicareta99');
  assert.equal(v.status, 403); assert.equal(v.body.ticket, undefined);
});
test('NÃO libera: ID mal formado (injeção)', async () => {
  for (const id of ['cs_live_../../v1/charges', 'pi_123', '', 'cs_live_abc?expand[]=x', 123])
    assert.equal((await verify(deps({sessao: sessaoPaga()}), id)).status, 400);
});
test('NÃO funciona: chave de TESTE da Stripe em produção (cartão 4242)', async () => {
  const env = {...ENV_OK, STRIPE_SECRET_KEY: 'sk_test_xxx'};
  const s = sessaoPaga({s: x => { x.livemode = false; x.payment_intent.livemode = false; }});
  assert.equal((await verify(deps({sessao: s, env}))).status, 503);
  assert.equal((await tratar(req({action: 'checkout'}), deps({env}))).status, 503);
});
test('NÃO funciona: segredo do ticket fraco ou ausente', async () => {
  assert.equal((await verify(deps({sessao: sessaoPaga(), env: {...ENV_OK, GUIA_TICKET_SECRET: 'curto'}}))).status, 503);
  // sem GUIA_TICKET_SECRET: deriva da chave da Stripe e funciona
  const semSegredo = {...ENV_OK}; delete semSegredo.GUIA_TICKET_SECRET;
  assert.equal((await verify(deps({sessao: sessaoPaga(), env: semSegredo}))).status, 200);
});

test('NÃO entrega parte: ticket forjado, adulterado, vencido ou de outro servidor', async () => {
  const d = deps({sessao: sessaoPaga()});
  const {body} = await verify(d);
  const [corpo, sig] = body.ticket.split('.');
  const falso = Buffer.from(JSON.stringify({sid: SID, exp: 9999999999})).toString('base64url');
  const casos = [
    'qualquercoisa', '', null, 42, body.ticket + 'x', falso + '.' + sig, corpo + '.' + 'A'.repeat(43), body.ticket + '.extra'
  ];
  for (const ticket of casos) assert.equal((await tratar(req({action: 'part', ticket, i: 0}), d)).status, 403, String(ticket));
  // mesmo ticket válido, 16 minutos depois → vencido
  assert.equal((await tratar(req({action: 'part', ticket: body.ticket, i: 0}), {...d, agora: AGORA + 16 * 60000})).status, 403);
  // ticket assinado com outro segredo
  const outro = deps({sessao: sessaoPaga(), env: {...ENV_OK, GUIA_TICKET_SECRET: 'y'.repeat(48)}});
  const t2 = (await verify(outro)).body.ticket;
  assert.equal((await tratar(req({action: 'part', ticket: t2, i: 0}), d)).status, 403);
  // índice fora do intervalo
  for (const i of [-1, 99, 1.5, '0']) assert.equal((await tratar(req({action: 'part', ticket: body.ticket, i}), d)).status, 400);
});

test('checkout: preço, produto e retorno são definidos pelo servidor, não pelo navegador', async () => {
  const log = [];
  const r = await tratar(req({action: 'checkout', preco: 1, unit_amount: 1, success_url: 'https://golpe.com'}), deps({log}));
  assert.equal(r.status, 200);
  const form = new URLSearchParams(log[0].init.body);
  assert.equal(form.get('line_items[0][price_data][unit_amount]'), '1990');
  assert.equal(form.get('line_items[0][price_data][currency]'), 'eur');
  assert.equal(form.get('metadata[produto]'), PRODUTO);
  assert.equal(form.get('payment_intent_data[metadata][produto]'), PRODUTO);
  assert.equal(form.get('allow_promotion_codes'), 'false');
  assert.equal(form.get('success_url'), 'https://bora.ie/guia/#compra={CHECKOUT_SESSION_ID}');
  assert.equal(form.get('cancel_url'), 'https://bora.ie/guia/');
  assert.equal(log[0].init.headers.Authorization, 'Bearer rk_live_xxx');
});

test('rejeita métodos e formatos estranhos', async () => {
  const d = deps({sessao: sessaoPaga()});
  assert.equal((await tratar(new Request('https://bora.ie/x', {method: 'GET'}), d)).status, 405);
  assert.equal((await tratar(new Request('https://bora.ie/x', {method: 'POST', body: '{}', headers: {'Content-Type': 'text/plain'}}), d)).status, 415);
  assert.equal((await tratar(new Request('https://bora.ie/x', {method: 'POST', body: 'x'.repeat(5000), headers: {'Content-Type': 'application/json'}}), d)).status, 413);
  assert.equal((await tratar(req({action: 'baixar_tudo'}), d)).status, 400);
});

test('PDF inválido ou vazio nunca é servido', () => {
  assert.throws(() => prepararPdf(Buffer.from('<html>erro</html>'.repeat(100))));
});
