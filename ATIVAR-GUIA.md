# Venda do guia "BORA Explorar a Irlanda"

## Como a trava funciona

1. O comprador clica em **Comprar**. O servidor (`netlify/functions/guia`) cria o checkout na Stripe com o preço (€19,90), a moeda e o produto fixos. O navegador não consegue alterar nada disso.
2. A Stripe devolve o comprador para `bora.ie/guia/#compra=cs_live_…`.
3. O servidor consulta a Stripe com a chave secreta. O PDF só é liberado se **todas** estas condições forem verdadeiras:
   - a sessão foi criada por este servidor para este guia;
   - o pagamento é live, em EUR, no valor exato;
   - o pagamento foi concluído e capturado;
   - não houve reembolso (total ou parcial), chargeback ou bloqueio do Radar;
   - a compra tem até 30 dias.
4. Quando tudo confere, o servidor emite um ticket assinado (HMAC), válido por 15 minutos, e entrega o PDF em partes. O navegador confere o SHA-256 do arquivo.
5. Se uma chave **de teste** da Stripe estiver em produção, o servidor se recusa a funcionar.

## Onde fica o PDF

O repositório é público. Por isso ele guarda apenas `privado/guia-2027.enc.NN` (+ `partes.txt`), o PDF criptografado com AES-256-GCM, que é ilegível sem a chave.
Durante o build, `montar.mjs` decifra o arquivo com a variável secreta `GUIA_PDF_KEY` e publica só a versão criptografada em `/guia-dados/`. A função decifra o PDF em memória, com a mesma chave, apenas depois de confirmar o pagamento. O PDF legível nunca vai para `public/`.
- Se a chave estiver errada ou o arquivo tiver sido adulterado, o build falha.
- Se `GUIA_PDF_KEY` faltar em produção, o deploy é bloqueado.

## Variáveis na Netlify (Site configuration → Environment variables)

| Nome | Valor | Escopo |
|---|---|---|
| `STRIPE_SECRET_KEY` | chave restrita `rk_live_…` (permissões: Checkout Sessions **Write**, PaymentIntents **Read**, Charges **Read**) | Functions |
| `GUIA_PDF_KEY` | conteúdo do arquivo `CHAVE-PDF-GUIA-NAO-COMPARTILHAR.txt` | Builds |

Marque as duas como **secretas**.

## Atualizar o PDF numa nova edição
Peça ao Claude que gere novos `privado/guia-2027.enc.NN` (+ `partes.txt`) e `.sha256` com a mesma chave. Depois, suba os arquivos.

## Comprador que perdeu o link
Na Stripe, abra o pagamento e copie o ID `cs_live_…` da Checkout Session. Envie ao comprador o link `https://bora.ie/guia/#compra=cs_live_…`. Ele vale por 30 dias desde a compra.

## Testes
Rode `npm install && npm test`. São 31 cenários de compra legítima e tentativas de burla.
