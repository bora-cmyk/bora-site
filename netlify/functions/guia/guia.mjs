// Endpoint: POST /.netlify/functions/guia
// O PDF criptografado é publicado em /guia-dados/ (ilegível sem a chave).
// Esta função só o decifra, com GUIA_PDF_KEY, depois de confirmar o pagamento na Stripe.
import {tratar, carregarPdfCifrado} from './nucleo.mjs';

const ORIGENS = /^https:\/\/((www\.)?bora\.ie|[a-z0-9-]+--charming-moxie-cc0571\.netlify\.app|charming-moxie-cc0571\.netlify\.app)$/;
let cache;

export default (req) => {
  const origem = new URL(req.url).origin;
  const pdf = async () => {
    if (cache) return cache;
    if (!ORIGENS.test(origem)) throw Error('origem não permitida: ' + origem);
    cache = await carregarPdfCifrado(origem, Netlify.env.get('GUIA_PDF_KEY'), fetch);
    return cache;
  };
  return tratar(req, {env: k => Netlify.env.get(k), fetch, pdf});
};

