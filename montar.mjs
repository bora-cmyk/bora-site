import {readFileSync,writeFileSync,mkdirSync,cpSync,existsSync} from 'node:fs';
import {createDecipheriv,createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';
process.chdir(fileURLToPath(new URL('.',import.meta.url)));
if(!existsSync('index.html'))throw Error('A página inicial da BORA precisa permanecer na raiz do repositório.');
const src=readFileSync('index.html','utf8');
const menu=/<div\b[^>]*\bid=["']navlinks["'][^>]*>[\s\S]*?<\/div>/i;
const oldMenu=src.match(menu)?.[0];
if(!oldMenu||!src.includes('#agenda')||!src.toLowerCase().includes('bora')||src.includes('\uFFFD'))throw Error('O menu do site mudou. Confira a página inicial antes do deploy.');
const link='<a href="/guia/">Guia da Irlanda</a>';
const page=oldMenu.includes('/guia/')?src:src.replace(menu,()=>oldMenu.replace(/<a\b[^>]*href=["']#blog["'][^>]*>/i,m=>link+'\n    '+m));
if(!page.match(menu)?.[0].includes('/guia/'))throw Error('Não foi possível instalar o guia antes de Blog.');
mkdirSync('public',{recursive:true});
writeFileSync('public/index.html',page);
cpSync('guia','public/guia',{recursive:true});
cpSync('links','public/links',{recursive:true});
// Site novo: páginas de passeio, blog, textos legais, estilos, imagens e arquivos para buscadores.
for(const x of ['a','passeios','blog','termos','cancelamento','robots.txt','sitemap.xml','404.html']){
  if(!existsSync(x))throw Error('Falta '+x+'. Rode: python3 fontes/gerar.py');
  cpSync(x,'public/'+x,{recursive:true});
}
if(existsSync('public/privado')||existsSync('public/netlify')||existsSync('public/fontes'))throw Error('Saída insegura.');

console.log('Página da BORA e guia prontos em public.');

// ---- PDF do guia: o repositório só tem a versão CRIPTOGRAFADA (AES-256-GCM).
// Aqui ele é aberto com a chave GUIA_PDF_KEY (variável secreta da Netlify) e
// gravado no armazenamento privado do deploy (Netlify Blobs), nunca em public/.
const chave=process.env.GUIA_PDF_KEY;
if(!chave){
  if(process.env.CONTEXT==='production')throw Error('GUIA_PDF_KEY ausente: o guia não pode ser entregue. Deploy de produção bloqueado.');
  console.warn('GUIA_PDF_KEY ausente: prévia sem PDF do guia.');
}else{
  const partes=Number(readFileSync('privado/partes.txt','utf8'));
  if(!Number.isSafeInteger(partes)||partes<1||partes>99)throw Error('privado/partes.txt inválido.');
  const enc=Buffer.concat(Array.from({length:partes},(_,i)=>readFileSync('privado/guia-2027.enc.'+String(i+1).padStart(2,'0'))));
  if(enc.subarray(0,5).toString()!=='BORA1')throw Error('Arquivo criptografado do guia inválido.');
  const d=createDecipheriv('aes-256-gcm',Buffer.from(chave,'base64url'),enc.subarray(5,17));
  d.setAuthTag(enc.subarray(enc.length-16));
  const pdf=Buffer.concat([d.update(enc.subarray(17,enc.length-16)),d.final()]); // falha se chave errada ou arquivo adulterado
  const hash=createHash('sha256').update(pdf).digest('hex');
  if(hash!==readFileSync('privado/guia-2027.sha256','utf8').trim())throw Error('PDF do guia não confere com o hash registrado.');
  // Publica só a versão CRIPTOGRAFADA (a função decifra após confirmar o pagamento).
  mkdirSync('public/guia-dados',{recursive:true});
  for(const f of ['partes.txt','guia-2027.sha256',...Array.from({length:partes},(_,i)=>'guia-2027.enc.'+String(i+1).padStart(2,'0'))])cpSync('privado/'+f,'public/guia-dados/'+f);
  console.log('PDF do guia verificado ('+pdf.length+' bytes); versão criptografada publicada em /guia-dados/.');
}
