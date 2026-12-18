// Endpoint: POST /.netlify/functions/guia
// O PDF fica no armazenamento privado do deploy (Netlify Blobs), gravado pelo
// build a partir da versão criptografada do repositório. Veja ATIVAR-GUIA.md.
import {getDeployStore} from '@netlify/blobs';
import {tratar, prepararPdf} from './nucleo.mjs';

let cache;
async function pdf() {
  if (cache) return cache;
  const dados = await getDeployStore().get('guia-2027.pdf', {type: 'arrayBuffer'});
  if (!dados) throw Error('PDF do guia não encontrado no armazenamento do deploy');
  cache = prepararPdf(Buffer.from(dados));
  return cache;
}

export default (req) => tratar(req, {env: k => Netlify.env.get(k), fetch, pdf});
