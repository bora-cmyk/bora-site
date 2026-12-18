'use strict';
const one=s=>document.querySelector(s),all=s=>[...document.querySelectorAll(s)];
const preview=location.protocol==='file:'||document.documentElement.hasAttribute('data-preview');
const formatter=new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Dublin',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',second:'2-digit',hourCycle:'h23'});
function dublinDate(t){
 const p=Object.fromEntries(formatter.formatToParts(t).map(part=>[part.type,part.value]));
 return Date.UTC(+p.year,+p.month-1,+p.day,+p.hour,+p.minute,+p.second);
}
function nextSaturday(now){
 const local=new Date(dublinDate(now));
 const wallTime=Date.UTC(local.getUTCFullYear(),local.getUTCMonth(),local.getUTCDate()+(6-local.getUTCDay()||7));
 return wallTime-(dublinDate(wallTime)-wallTime);
}
let saturday=nextSaturday(Date.now());
function tick(){
 const t=Date.now();
 if(t>=saturday)saturday=nextSaturday(t);
 const s=Math.ceil((saturday-t)/1000);
 const parts=[Math.floor(s/86400),Math.floor(s/3600)%24,Math.floor(s/60)%60,s%60];
 all('.clock b').forEach((el,i)=>el.textContent=String(parts[i]).padStart(2,'0'));
}
tick();setInterval(tick,1000);
const vid=one('video'),pause=one('#pause');
function videoState(){
 pause.setAttribute('aria-label',vid.paused?'Reproduzir vídeo':'Pausar vídeo');
 one('#pause path').setAttribute('d',vid.paused?'M5 3l11 7-11 7z':'M7 4v12m6-12v12');
}
function start(){vid.play().catch(videoState)}
let auto=!matchMedia('(prefers-reduced-motion: reduce)').matches;
vid.onplay=vid.onpause=videoState;videoState();
pause.onclick=()=>{auto=vid.paused;if(auto)start();else vid.pause()};
vid.ontimeupdate=()=>{one('#place').textContent=['Cliffs of Moher','Dublin','Howth','Glendalough','Galway','Cliffs of Moher'][Math.min(5,Math.floor((vid.currentTime+.25)/3))]};
new IntersectionObserver(([e])=>{if(!e.isIntersecting)vid.pause();else if(auto)start()},{rootMargin:'100px'}).observe(vid);
const tabs=all('.choices button');
tabs.forEach((b,i)=>b.onclick=()=>{
 tabs.forEach(t=>t.setAttribute('aria-pressed',String(t===b)));
 all('#options>div').forEach((part,j)=>part.hidden=i!==j);
});
const reader=one('#reader'),pages=one('#pages'),notice=one('#notice'),dock=one('#dock');
let page=0;
function sticky(){
 dock.hidden=one('.purchase').getBoundingClientRect().bottom>0||one('#oferta .primary').getBoundingClientRect().top<innerHeight&&one('#oferta .primary').getBoundingClientRect().bottom>0||reader.open||notice.open;
}
addEventListener('scroll',sticky,{passive:true});addEventListener('resize',sticky);sticky();
function scaleReader(on){
 pages.classList.toggle('big',on);one('#zoom').textContent=on?'Ajustar':'Ampliar';
 pages.scrollTo(0,0);
}
function show(index){
 page=(index+4)%4;
 all('#pages img').forEach((el,i)=>el.hidden=page!==i);
 one('#count').textContent=(page+1)+' de 4';
 scaleReader(false);
}
one('#next').onclick=()=>show(page+1);one('#prev').onclick=()=>show(page-1);
one('#zoom').onclick=pages.onclick=()=>scaleReader(!pages.classList.contains('big'));
reader.onkeydown=e=>{if(e.key==='ArrowRight')show(page+1);if(e.key==='ArrowLeft')show(page-1)};
all('[data-read]').forEach(b=>b.onclick=()=>{show(0);reader.showModal();sticky()});
all('[data-close]').forEach(b=>b.onclick=()=>b.closest('dialog').close());
all('dialog').forEach(d=>{d.onclose=sticky;d.addEventListener('click',e=>{if(e.target!==d)return;const r=d.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)d.close()})});
const retry = one('#retry');
const download = one('#download');
const progress = one('#transfer');
const cover = one('#purchased-book');
const help = one('#buyer-help');
const saveTip = one('#save-tip');
const confirmationId = new URLSearchParams(location.hash.slice(1)).get('compra');
const validSession = /^cs_(test|live)_[A-Za-z0-9]{12,240}$/;
let waiting = false;
let completedUrl = '';
let pendingTimer;
let attempts = 0;

function showNotice(title, description, paid = false) {
  one('#message').textContent = title;
  one('#detail').textContent = description;
  cover.hidden = !paid;
  for (const element of [progress, retry, download, help, saveTip]) element.hidden = true;
  if (!notice.open) notice.showModal();
  sticky();
}

function showRetry(label, action) {
  retry.textContent = label;
  retry.onclick = action;
  retry.hidden = false;
}
function busy(value) {
  all('[data-buy]').forEach(button => {
    button.disabled = value;
    button.setAttribute('aria-busy', String(value));
  });
}
addEventListener('pageshow', () => busy(false));
async function call(body, binary = false) {
  const response = await fetch('/.netlify/functions/guia', {
    method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(body),
    cache:'no-store', signal:AbortSignal.timeout(30000)
  });
  if (!response.ok) throw Object.assign(new Error('Serviço indisponível'), {status: response.status});
  return binary ? response.arrayBuffer() : response.json();
}
function showThanks() {
  showNotice('Obrigado por viajar com a BORA!', 'Seu pagamento de €19,90 foi confirmado. Baixe o BORA Explorar a Irlanda e escolha o destino da sua próxima folga.', true);
  download.href = completedUrl;
  download.download = 'BORA-Explorar-a-Irlanda-2027.pdf';
  download.hidden = saveTip.hidden = false;
}
async function purchase() {
  if (preview) {
    showNotice('Prévia da compra', 'Na página publicada, o botão abre o checkout da BORA na Stripe. Veja como o comprador recebe o guia após a confirmação.');
    showRetry('Ver prévia do agradecimento', () => {
      showNotice('Obrigado por viajar com a BORA!', 'Prévia da mensagem para quem pagou €19,90. Na compra confirmada, aparece aqui o botão para baixar o guia completo.', true);
      showRetry('Ler a amostra de Howth', () => { notice.close(); show(0); reader.showModal(); sticky(); });
    });
    return;
  }
  busy(true);
  try {
    const {url} = await call({action:'checkout'});
    const target = new URL(url);
    if (!['https://checkout.stripe.com','https://buy.stripe.com'].includes(target.origin)) throw Error();
    location.assign(target.href);
  } catch {
    busy(false);
    showNotice('O checkout está indisponível', 'Tente abrir o pagamento novamente em alguns minutos.');
    showRetry('Tentar novamente', () => { notice.close(); purchase(); });
    help.hidden = false;
  }
}
all('[data-buy]').forEach(button => button.onclick = purchase);
async function prepareDownload(id) {
  if (completedUrl) { showThanks(); return; }
  if (waiting) { if (!notice.open) notice.showModal(); return; }
  waiting = true;
  clearTimeout(pendingTimer);
  showNotice('Conferindo seu pagamento', 'Estamos consultando a Stripe. Mantenha esta página aberta por um instante.');
  let paid = false;
  try {
    const receipt = await call({action:'verify', id});
    if (receipt.state === 'expired') {
      showNotice('Esta sessão de compra terminou', 'A Stripe encerrou este checkout sem confirmar o pagamento. Se houver uma cobrança no seu cartão, fale com a BORA antes de tentar outra vez.');
      help.hidden = false;
      showRetry('Voltar à página do guia', () => { location.replace(location.pathname); });
      return;
    }
    if (receipt.state === 'pending') {
      showNotice('Aguardando a confirmação da Stripe', 'O guia aparece aqui assim que o pagamento for confirmado. Se já pagou, aguarde nesta página.');
      showRetry('Conferir pagamento', () => prepareDownload(id));
      help.hidden = false;
      if (++attempts < 6) pendingTimer = setTimeout(() => { if (notice.open) prepareDownload(id); }, 5000);
      return;
    }
    if (receipt.state !== 'paid' || !receipt.ticket || !Number.isSafeInteger(receipt.size) ||
        receipt.size <= 0 || !Number.isSafeInteger(receipt.step) || receipt.step <= 0 ||
        receipt.count !== Math.ceil(receipt.size / receipt.step) || !/^[a-f0-9]{64}$/.test(receipt.hash)) throw Error();
    paid = true;
    showNotice('Pagamento confirmado', 'Estamos preparando seu PDF para download.', true);
    progress.value = 0;
    progress.hidden = false;
    const parts = [];
    for (let i = 0; i < receipt.count; i++) {
      const part = await call({action:'part', ticket:receipt.ticket, i}, true);
      if (part.byteLength !== Math.min(receipt.step, receipt.size - receipt.step*i)) throw Error();
      parts.push(part);
      progress.value = Math.round(100 * (i+1) / receipt.count);
      one('#detail').textContent = 'Preparando seu PDF… ' + progress.value + '%';
    }
    const pdf = new Blob(parts, {type:'application/pdf'});
    const digest = new Uint8Array(await crypto.subtle.digest('SHA-256', await pdf.arrayBuffer()));
    const hash = Array.from(digest, value => value.toString(16).padStart(2,'0')).join('');
    if (hash !== receipt.hash) throw Error();
    completedUrl = URL.createObjectURL(pdf);
    if (notice.open) showThanks();
  } catch (error) {
    if (error.status === 410) {
      showNotice('O prazo deste link terminou', 'Para recuperar seu guia, envie o comprovante de pagamento à BORA pelo Instagram.');
    } else {
      showNotice(paid ? 'Vamos retomar seu download?' : 'Ainda não conseguimos consultar sua compra',
        paid ? 'Seu pagamento foi confirmado. Verifique a conexão e toque abaixo para carregar o PDF novamente. Você já pagou pelo guia.' :
        'Se você já pagou, tente conferir a compra novamente. Caso precise de ajuda, fale com a BORA com o comprovante.', paid);
      showRetry(paid ? 'Carregar o PDF novamente' : 'Conferir pagamento', () => prepareDownload(id));
    }
    help.hidden = false;
  } finally { waiting = false; }
}

if (!preview && confirmationId && validSession.test(confirmationId)) {
  const reopen = document.createElement('button');
  reopen.className = 'textlink';
  reopen.textContent = 'Acessar minha compra';
  one('.sample-line').replaceChildren(reopen);
  reopen.onclick = () => prepareDownload(confirmationId);
  all('[data-buy]').forEach(button => { button.textContent = 'Acessar minha compra'; button.onclick = reopen.onclick; });
  prepareDownload(confirmationId);
}
