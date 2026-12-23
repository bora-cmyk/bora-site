# bora-site

Site da Bora Tours. O Netlify roda `node montar.mjs` e publica a pasta `public/`.

## Abrir uma data nova, mudar vagas, cupons ou links da Stripe

Edite `a/js/dados.js`. O arquivo tem um exemplo comentado de cada campo. Não precisa rodar nada: salve no GitHub e o Netlify publica.

## Mudar textos, perguntas ou artigos do blog

1. Edite `fontes/conteudo.py`.
2. Rode `python3 fontes/gerar.py` na pasta do site. Ele refaz as páginas e o `sitemap.xml`.
3. Salve tudo no GitHub, inclusive as páginas refeitas.

A pasta `fontes/` nunca vai para o ar.

## Guia pago

A página de venda é `guia/index.html`, com o visual em `guia/guia.css`. A compra e a entrega do PDF (`guia/guia.js`, `netlify/` e `privado/`) não mudaram. Veja `ATIVAR-GUIA.md`.

## Preços dos passeios

Não aparecem no site. Ficam em `a/js/site.js` só para somar o total na tela de reserva, quando houver data aberta.
