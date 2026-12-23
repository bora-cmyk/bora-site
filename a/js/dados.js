/* =====================================================================
   DADOS QUE VOCÊ EDITA: datas, vagas e cupons
   =====================================================================
   DATAS
   destino: 'wicklow', 'galway' ou 'belfast'
   data:    'ANO-MÊS-DIA'
   vagas:   quantas restam (8 ou menos mostra "Últimas vagas", 0 mostra "Esgotado")

   Exemplo (copie a linha para dentro de saidas, sem as duas barras):
   // { destino: 'galway', data: '2027-03-29', vagas: 40 },
*/
window.BORA_DADOS = {
  saidas: [
  ],

  /* Destinos que mostram "Quero ser avisado" enquanto não têm data */
  interesse: ['wicklow', 'galway', 'belfast'],

  /* CUPONS (0.10 = 10%). O desconto cobrado depende do link da Stripe. */
  cupons: {
    BIANCA10: 0.10,
    EDUBLIN15: 0.15,
    BORA5: 0.05
  },

  /* LINKS DE PAGAMENTO DA STRIPE */
  pagamento: {
    wicklow: 'https://buy.stripe.com/28EcN6ckW1tebZy8OOb7y06',
    galway: 'https://buy.stripe.com/bJe6oIgBc8VG3t2d54b7y05',
    belfast: 'https://buy.stripe.com/7sY28s2Km3Bmd3C0iib7y01'
  }
};
