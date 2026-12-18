// Webhook da Stripe → aviso por e-mail de cada compra confirmada.
// Não confiamos no corpo do aviso: pegamos só o ID da sessão e consultamos a
// própria Stripe com a chave secreta. Só avisa se estiver PAGO de verdade.
// Envio: formulário "venda-confirmada" do Netlify Forms (notificação por e-mail
// configurada no painel da Netlify). Cada venda é avisada uma única vez.
import {getStore} from '@netlify/blobs';
import {PRODUTO} from '../guia/nucleo.mjs';

const SESSAO = /^cs_(test|live)_[A-Za-z0-9]{12,240}$/;
const ORIGENS = /^https:\/\/((www\.)?bora\.ie|[a-z0-9-]+--charming-moxie-cc0571\.netlify\.app|charming-moxie-cc0571\.netlify\.app)$/;
const ok = (msg) => new Response(msg, {status: 200});
const eur = c => '€' + (c / 100).toFixed(2).replace('.', ',');

export default async (req) => {
  if (req.method !== 'POST') return new Response('método', {status: 405});
  const chave = Netlify.env.get('STRIPE_SECRET_KEY') || '';
  let evento;
  try { evento = JSON.parse(await req.text()); } catch { return new Response('json', {status: 400}); }
  if (!['checkout.session.completed', 'checkout.session.async_payment_succeeded'].includes(evento?.type)) return ok('ignorado');
  const sid = evento?.data?.object?.id;
  if (typeof sid !== 'string' || !SESSAO.test(sid)) return new Response('id', {status: 400});

  const r = await fetch('https://api.stripe.com/v1/checkout/sessions/' + sid + '?expand[]=line_items', {
    headers: {Authorization: 'Bearer ' + chave}, signal: AbortSignal.timeout(15000)
  });
  if (!r.ok) { console.warn('[webhook] sessão não encontrada na Stripe', sid.slice(0, 16), r.status); return ok('desconhecida'); }
  const s = await r.json();
  if (s.payment_status !== 'paid' || s.livemode !== /_live_/.test(chave)) return ok('não pago');

  let vistos = null;
  try { vistos = getStore({name: 'vendas-notificadas', consistency: 'strong'}); if (await vistos.get(sid)) return ok('já avisado'); }
  catch (e) { console.warn('[webhook] dedup indisponível:', e.message); vistos = null; }

  const produto = s.metadata?.produto === PRODUTO ? 'Guia BORA Explorar a Irlanda (PDF)'
    : (s.line_items?.data?.map(l => `${l.quantity}× ${l.description}`).join(', ') || 'Compra no site');
  const data = new Date(s.created * 1000).toLocaleString('pt-BR', {timeZone: 'Europe/Dublin'});
  const pi = typeof s.payment_intent === 'string' ? s.payment_intent : '';
  const campos = {
    'form-name': 'venda-confirmada',
    produto,
    valor: eur(s.amount_total ?? 0),
    comprador_nome: s.customer_details?.name || '(não informado)',
    comprador_email: s.customer_details?.email || '(não informado)',
    data_hora_dublin: data,
    sessao_stripe: sid,
    ver_na_stripe: pi ? 'https://dashboard.stripe.com/payments/' + pi : 'https://dashboard.stripe.com/payments'
  };
  const origem = new URL(req.url).origin;
  if (!ORIGENS.test(origem)) { console.error('[webhook] origem inesperada', origem); return new Response('origem', {status: 500}); }
  const f = await fetch(origem + '/', {
    method: 'POST', headers: {'Content-Type': 'application/x-www-form-urlencoded'},
    body: new URLSearchParams(campos).toString(), signal: AbortSignal.timeout(15000)
  });
  if (!f.ok) { console.error('[webhook] Netlify Forms falhou', f.status); return new Response('forms', {status: 500}); } // Stripe tenta de novo
  try { await vistos?.set(sid, data); } catch (e) { console.warn('[webhook] dedup não gravou:', e.message); }
  console.log('[webhook] venda avisada', sid.slice(0, 16), campos.valor, produto);
  return ok('avisado');
};
