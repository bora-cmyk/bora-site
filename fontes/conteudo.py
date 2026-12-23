# Conteúdo do site da Bora. Textos, passeios, dúvidas e artigos ficam aqui.
# Depois de editar, rode: python3 fontes/gerar.py
DATA='2026-12-22'
CARONA={ # passeios
'wicklow':dict(nome='Wicklow',titulo='Bora pra Wicklow',
 h1='Wicklow em português',
 title='Passeio em Wicklow saindo de Dublin, em português | Bora Tours',
 desc='Passeio de 1 dia em Wicklow com guia brasileiro: Jardins de Powerscourt com ingresso incluído e o mosteiro de Glendalough. Saída do centro de Dublin.',
 capa='glendalough',capa_alt='Igreja de St Kevin, com o campanário de pedra, no vale de Glendalough',capa_pos='50% 82%',
 curto='Lagos, montanhas e um mosteiro do século VI',
 rota='Powerscourt, Glendalough e as montanhas',
 mapa='Powerscourt, Glendalough e as montanhas de Wicklow. Fica 1 hora ao sul de Dublin.',
 resumo='O passeio da Bora em Wicklow dura um dia, sai do The Church, na Mary Street, em Dublin, e visita os Jardins de Powerscourt, com ingresso incluído, e o mosteiro de Glendalough, do século VI. O guia é brasileiro e a narração é toda em português.',
 fatos=[('Duração','O dia inteiro, ida e volta'),('Embarque','The Church, Mary Street, Dublin 1'),('Caminhada','Leve a moderada, com trilhas curtas em Glendalough')],
 passos=[('Manhã','Saída de Dublin','O ônibus parte da frente do The Church, na Mary Street, rumo ao sul.',None,None,0),
 ('Primeira parada','Powerscourt','Jardins italiano, japonês e murado, lago e chafariz, com a montanha Great Sugar Loaf ao fundo. O ingresso já está pago.','powerscourt','O palácio de Powerscourt visto do outro lado do lago',3),
 ('Meio-dia','Glendalough','O mosteiro que St Kevin fundou no século VI, a torre redonda de cerca de 30 metros e a trilha até os lagos.','lago','O lago superior de Glendalough entre as montanhas',6),
 ('Tarde','Almoço no pub','Pausa livre para comer num pub tradicional. A gente indica os melhores. O almoço é por sua conta.',None,None,6),
 ('Fim do dia','A volta pelas montanhas','O retorno cruza as montanhas de Wicklow até Dublin.','vale','Ruínas de pedra no vale de Glendalough, em Wicklow',6)],
 inclui=['Transporte de ida e volta','Ingresso dos Jardins de Powerscourt','Guia brasileiro o dia todo','WiFi grátis no ônibus'],
 fora=['Almoço, livre no pub'],
 combina='Quem quer um dia leve, casais e famílias com crianças',
 perg=[('Qual é a distância de Wicklow até Dublin?','As montanhas de Wicklow começam logo ao sul de Dublin. A viagem até a região leva cerca de 1 hora.'),
 ('O ingresso de Powerscourt está incluído?','Sim. A sua vaga já inclui a entrada nos Jardins de Powerscourt, o transporte e o guia.'),
 ('Precisa caminhar muito em Glendalough?','Não. São trilhas curtas entre o mosteiro e os lagos. Vá de tênis confortável, porque o chão pode estar molhado.')]),
'galway':dict(nome='Galway',titulo='Bora pra Galway',
 h1='Cliffs of Moher e Galway em português',
 title='Cliffs of Moher e Galway saindo de Dublin, em português | Bora Tours',
 desc='Passeio de 1 dia aos Cliffs of Moher e a Galway com guia brasileiro. Ingresso incluído, 2 horas nos penhascos e parada no Poulnabrone. Saída às 7h de Dublin.',
 capa='moher-sol',capa_alt='Os Cliffs of Moher ao pôr do sol, com o mar batendo na base',capa_pos='40% 50%',
 curto='Os Cliffs of Moher e a cidade de Galway',
 rota='Cliffs of Moher, Poulnabrone e Galway',
 mapa='Cliffs of Moher, Poulnabrone e a costa atlântica. Sai às 7h, volta às 19h30.',
 resumo='O passeio da Bora aos Cliffs of Moher sai de Dublin às 7h e volta às 19h30. São 2 horas livres nos penhascos de 214 metros, com ingresso incluído, parada no Poulnabrone Dolmen, a estrada da costa e pouco mais de 2 horas em Galway. O guia é brasileiro.',
 fatos=[('Horário','Embarque às 6h45, volta às 19h30'),('Embarque','The Church, Mary Street, Dublin 1'),('Caminhada','Leve, em terreno plano')],
 passos=[('6h45','Embarque em Dublin','Em frente ao The Church, na Mary Street. O ônibus sai às 7h em ponto pela M4 e M6.',None,None,0),
 ('8h20','Athlone','Vinte minutos para café, banheiro e esticar as pernas, bem no meio do país.',None,None,4),
 ('10h45','Cliffs of Moher','Duas horas livres nos penhascos de 214 metros, com a O\'Brien\'s Tower e o Visitor Centre. O ingresso está incluído.','moher-topo','Os Cliffs of Moher num dia de sol, vistos da borda',10),
 ('12h45','Poulnabrone','Vinte minutos no dólmen de pedra que está de pé no Burren há mais de 5.000 anos.','dolmen','O Poulnabrone Dolmen no planalto de pedra do Burren',12),
 ('13h50','Estrada da costa','O ônibus segue a R477 pela Wild Atlantic Way, por Ballyvaughan e Kinvara. É só olhar pela janela.','burren','O chão de calcário do Burren até o horizonte',13),
 ('14h50','Galway','Duas horas e dez minutos livres no centro: Latin Quarter, Spanish Arch, lojas, cafés e música na rua.','galway-latin','Rua do Latin Quarter de Galway enfeitada com bandeirinhas',16),
 ('19h30','De volta a Dublin','Saída de Galway às 17h pela M6. O passeio termina onde começou, na Mary Street.','galway-cais','As casas coloridas do Long Walk, em Galway, na beira da água',16)],
 inclui=['Transporte de ida e volta','Ingresso dos Cliffs of Moher','Guia brasileiro o dia todo','WiFi grátis no ônibus'],
 fora=['Almoço, por conta própria nos Cliffs of Moher'],
 combina='Quem está na Irlanda pela primeira vez',
 perg=[('Quanto tempo o passeio fica nos Cliffs of Moher?','Duas horas livres, das 10h45 às 12h45. Dá tempo de andar pelos mirantes, subir até a O\'Brien\'s Tower e visitar o Visitor Centre.'),
 ('O ingresso dos Cliffs of Moher está incluído?','Sim. A sua vaga já inclui a entrada, o transporte e o guia.'),
 ('Que horas o ônibus volta para Dublin?','A chegada prevista na Mary Street é às 19h30. O horário pode mudar com o trânsito e o clima.')]),
'belfast':dict(nome='Belfast',titulo='Bora pra Belfast',
 h1='Calçada dos Gigantes e Belfast em português',
 title="Giant's Causeway e Belfast em português, de Dublin | Bora Tours",
 desc="Passeio de 1 dia à Irlanda do Norte com guia brasileiro: Giant's Causeway com ingresso incluído, Dark Hedges, Carrick-a-Rede, Muros da Paz e Titanic Belfast.",
 capa='calcada',capa_alt="Colunas de basalto da Calçada dos Gigantes, o Giant's Causeway, na Irlanda do Norte",capa_pos='50% 62%',
 curto='Calçada dos Gigantes, Dark Hedges e Titanic',
 rota='Calçada dos Gigantes, Dark Hedges e Belfast',
 mapa="Calçada dos Gigantes, Dark Hedges, Carrick-a-Rede e os Muros da Paz. É o nosso dia mais longo.",
 resumo="O passeio da Bora à Irlanda do Norte dura um dia, sai do centro de Dublin e visita o Giant's Causeway, com ingresso incluído e 2 horas livres, a costa de Carrick-a-Rede, as Dark Hedges, os Muros da Paz e a parte externa do Titanic Belfast. O guia é brasileiro.",
 fatos=[('Duração','O dia inteiro, ida e volta'),('Ponte de Carrick-a-Rede','Opcional, paga à parte'),('Embarque','The Church, Mary Street, Dublin 1'),('Caminhada','Moderada, com terreno irregular')],
 passos=[('Manhã cedo','Saída de Dublin','Partida da Mary Street rumo ao norte, com o céu ainda clareando.',None,None,0),
 ('De manhã','A fronteira','Parada para café. Daqui em diante a moeda é a libra e você está no Reino Unido.',None,None,4),
 ('De manhã','Carrick-a-Rede','A ponte de corda fica quase 30 metros acima do mar. Atravessar é opcional e pago à parte.',None,None,10),
 ('Meio-dia','Calçada dos Gigantes',"Duas horas no Giant's Causeway, Patrimônio Mundial da UNESCO, com cerca de 40 mil colunas de basalto. O ingresso está incluído.",'colunas','Colunas hexagonais de basalto vistas de perto',11),
 ('À tarde','Almoço em Bushmills','Pausa livre na região da vila de Bushmills. O almoço é por sua conta.',None,None,11),
 ('À tarde','Dark Hedges','O túnel de faias que virou a Estrada do Rei em Game of Thrones.','hedges','O túnel de árvores das Dark Hedges, na Irlanda do Norte',12),
 ('Fim da tarde','Muros da Paz e Titanic','Passagem pelos muros e murais de Belfast e fotos do lado de fora do Titanic Belfast. A gente não entra no museu.','titanic','O prédio do Titanic Belfast atrás de um barco no cais',16),
 ('Noite','De volta a Dublin','O ônibus retorna para a Mary Street.',None,None,16)],
 inclui=['Transporte de ida e volta',"Ingresso do Giant's Causeway",'Guia brasileiro o dia todo','WiFi grátis no ônibus'],
 fora=['Almoço, livre em Bushmills','Travessia da ponte Carrick-a-Rede, opcional','Entrada no museu Titanic Belfast'],
 combina='Quem já conhece Dublin, e fãs de Game of Thrones',
 perg=[('Brasileiro precisa de documento para ir a Belfast?','Precisa. Belfast fica no Reino Unido. Leve passaporte válido e, se você mora na Irlanda, o IRP. Quem está de visita e não tem residência irlandesa precisa também da autorização eletrônica ETA. <a href="/blog/brasileiro-precisa-de-eta-para-belfast/">Veja o que muda em cada caso</a>.'),
 ('Preciso de libras?','A moeda na Irlanda do Norte é a libra. Leve um pouco em dinheiro ou use cartão.'),
 ('A ponte de Carrick-a-Rede está incluída?','Não. A travessia é opcional e paga à parte. Você escolhe na hora da reserva.')]),
}
FAQ=[
('Preciso falar inglês?','Não. O passeio é em português brasileiro do começo ao fim.'),
('Vou sozinho. Vou ficar perdido?','Não vai. A maioria dos passageiros vai sozinha, e o clima ajuda a puxar papo.'),
('Onde a gente se encontra?','Em frente ao The Church Bar & Restaurant, na Mary Street, Dublin 1. É um restaurante dentro de uma antiga igreja, perto da O\'Connell Street e a 2 minutos da parada Jervis da Luas.'),
('E se chover?','O passeio acontece com chuva ou sol. Se houver alerta climático oficial que impeça a viagem com segurança, a Bora cancela a saída e você escolhe entre outra data e o reembolso integral.'),
('Como funciona o pagamento?','Pelo site, com cartão, numa página segura da Stripe. O voucher chega no seu email.'),
('Posso cancelar ou remarcar?','As reservas não são reembolsáveis nem remarcáveis, porque a vaga é limitada e os custos são pagos antes. Se você não puder ir, pode passar a vaga para outra pessoa sem custo, avisando com 24 horas de antecedência. Os detalhes estão na <a href="/cancelamento/">Política de Cancelamento</a>.'),
('Preciso de passaporte para o passeio de Belfast?','Sim. Belfast fica na Irlanda do Norte, que é Reino Unido. Leve passaporte válido e, se você mora na Irlanda, o IRP. Turistas brasileiros precisam também da ETA. <a href="/blog/brasileiro-precisa-de-eta-para-belfast/">Entenda cada caso</a>.'),
('Qual passeio é melhor para a primeira viagem?','Galway, com os Cliffs of Moher, é o mais clássico. Wicklow é o mais leve. Belfast é para quem já conhece Dublin e quer ver o Norte. <a href="/blog/cliffs-of-moher-wicklow-ou-belfast/">Compare os três</a>.'),
('Quanto tempo livre tenho em cada parada?',"Duas horas nos Cliffs of Moher, duas horas no Giant's Causeway e pouco mais de duas horas em Galway. Paradas menores têm de 15 a 30 minutos."),
('Tem parada para almoço?','Sim, em todos os passeios. O almoço não está incluído.'),
('Os ônibus têm WiFi?','Têm, e é grátis. Também têm ar-condicionado e poltronas confortáveis.'),
('Tem banheiro no ônibus?','Depende do veículo do dia. De qualquer forma, a gente para em postos e cafés a cada 1h30 ou 2 horas de estrada.'),
('Criança paga?','Crianças a partir de 4 anos pagam o valor cheio. Menores de 4 anos viajam de graça no colo do responsável, desde que você avise antes.'),
('O que devo levar?','Roupa em camadas, casaco impermeável, tênis confortável, água, lanche e celular carregado. Para Belfast, leve também o documento. <a href="/blog/o-que-levar-em-um-bate-volta-na-irlanda/">Veja a lista completa</a>.'),
('Posso levar mala grande?','Não. Leve só uma mochila pequena. Mala grande não cabe no compartimento.'),
('Tem desconto para grupo?','Tem. Para turmas fechadas a gente monta um passeio privado com orçamento próprio pelo WhatsApp.'),
('Onde estaciono se for de carro?','Há estacionamentos pagos perto da Mary Street: Q-Park Jervis, Ilac e Arnotts. Se puder, venha de Luas e desça na parada Jervis, na linha vermelha.'),
('Tenho um cupom. Como uso?','Digite o código no campo de cupom na hora de reservar.'),
]
TERMOS=[
('Sobre a Bora','A Bora é uma operadora de excursões de um dia com saída de Dublin, oferecendo transporte fretado de empresas licenciadas e guia em português. Ao reservar, você concorda com estes termos.'),
('Reservas e pagamento','As reservas são feitas pelo site, com pagamento integral no ato via cartão, processado de forma segura pela Stripe. A vaga só é confirmada após a aprovação do pagamento, e o voucher é enviado ao email informado. É responsabilidade do cliente fornecer um email correto.'),
('Reservas não reembolsáveis e não remarcáveis','Por se tratar de serviço com capacidade limitada e custos contratados com antecedência (transporte, ingressos e reservas), todas as vendas são finais: <strong>não há reembolso nem remarcação de data</strong>, total ou parcial, em caso de desistência, não comparecimento (no-show) ou atraso no embarque. Ao concluir a compra, o cliente declara estar ciente e de acordo.'),
('Transferência de vaga','Caso não possa comparecer, o cliente pode transferir sua vaga para outra pessoa sem custo, desde que comunique a Bora com pelo menos 24 horas de antecedência, informando o nome do novo passageiro.'),
('Pontualidade','O embarque ocorre no horário informado, em frente ao The Church, Mary Street, Dublin 1. Recomendamos chegar 15 minutos antes. O veículo parte no horário e não há reembolso para quem perde o embarque.'),
('Alterações no roteiro','Os horários e a ordem das paradas são estimativas e podem ser ajustados sem aviso prévio em razão de trânsito, clima, condições das estradas, lotação dos pontos turísticos, horários de funcionamento dos locais ou outras situações fora do nosso controle.'),
('Cancelamento pela Bora','Em caso de força maior (alerta climático oficial, greve, bloqueio de estrada, falha do fornecedor de transporte ou número insuficiente de passageiros), a Bora poderá cancelar a saída. Nessa hipótese, e somente nela, o cliente poderá optar por uma nova data ou pelo reembolso integral.'),
('Ingressos não inclusos','Entradas opcionais (como a travessia da ponte Carrick-a-Rede) não estão incluídas no preço base, salvo indicação expressa. No roteiro de Belfast, a visita ao Titanic Belfast é feita apenas na área externa do museu. Não entramos na atração.'),
('Responsabilidade do cliente','O cliente é responsável por seu próprio comportamento, pertences e por seguir as orientações de segurança do guia, especialmente em penhascos, pontes e terrenos irregulares. A Bora não se responsabiliza por acidentes decorrentes do descumprimento dessas orientações.'),
('Imagem','Durante os tours são feitas fotos do grupo, que podem ser usadas para divulgação da Bora. Caso não queira aparecer, basta avisar o guia no dia.'),
('Documentação','O tour de Belfast cruza para a Irlanda do Norte (Reino Unido). É responsabilidade do cliente portar documento válido. A Bora não se responsabiliza por impedimentos de entrada.'),
]
CANCEL=[
('Reservas não são reembolsáveis nem remarcáveis','Cada saída tem vagas limitadas e a Bora contrata transporte e ingressos com antecedência, com base nas reservas confirmadas. Por isso, uma vez concluída a compra, não realizamos reembolso nem alteração de data em caso de desistência, não comparecimento ou atraso no embarque.'),
('A sua vaga não se perde','Se você não puder ir, pode passar a vaga para outra pessoa, sem custo nenhum. É só nos avisar pelo WhatsApp com no mínimo 24 horas de antecedência, informando o nome de quem vai no seu lugar.'),
('Se a Bora cancelar','Se precisarmos cancelar uma saída (por alerta climático oficial, problema com o transporte, estrada bloqueada ou número insuficiente de passageiros), você escolhe: remarca para outra data sem custo ou recebe o reembolso integral.'),
('Chuva não é cancelamento','Os tours acontecem com chuva ou sol. Só cancelamos em caso de alerta meteorológico oficial que impeça a viagem com segurança.'),
('Casos excepcionais','Emergências médicas graves com comprovante, por exemplo, podem ser analisadas individualmente, com sensibilidade e bom senso. Isso fica a critério da Bora e não constitui obrigação. Na dúvida, fale com a gente.'),
]
POSTS=[
dict(slug='brasileiro-precisa-de-eta-para-belfast',titulo='Brasileiro precisa de ETA para ir de Dublin a Belfast?',curto='Quem mora na Irlanda e quem está de visita seguem regras diferentes. Veja a sua.',
 desc='Brasileiro residente na Irlanda não precisa de ETA para ir a Belfast por terra. Turista precisa. Veja documentos, preço e validade, com as fontes oficiais.',img='belfast-prefeitura',alt='A prefeitura de Belfast, com a cúpula verde, na Irlanda do Norte',passeio='belfast',
 fontes=[('GOV.UK: ficha da ETA','https://homeofficemedia.blog.gov.uk/electronic-travel-authorisation/'),('GOV.UK: isenção para residentes na Irlanda','https://www.gov.uk/government/publications/electronic-travel-authorisation-irish-resident-exemption-caseworker-guidance/electronic-travel-authorisation-irish-resident-exemption-accessible'),('GOV.UK: nacionalidades que podem pedir a ETA','https://www.gov.uk/guidance/check-when-you-can-get-an-electronic-travel-authorisation-eta')],
 texto='''**Depende de onde você mora.** O brasileiro que mora legalmente na Irlanda e viaja de Dublin a Belfast não precisa de ETA, desde que possa provar a residência. O brasileiro que está na Irlanda como turista precisa da ETA, mesmo que cruze a fronteira de ônibus e ninguém peça documento.
| Sua situação | Precisa de ETA? | O que levar |
| Moro na Irlanda e tenho IRP | Não, saindo da Irlanda | Passaporte e IRP |
| Estou de visita na Irlanda | Sim | Passaporte com a ETA aprovada |
| Tenho também passaporte irlandês | Não | Passaporte irlandês |
## O que é a ETA?
ETA é a sigla de Electronic Travel Authorisation, uma autorização eletrônica para entrar no Reino Unido. Ela é exigida de quem não precisa de visto para visitas curtas, e o Brasil está nessa lista. Não é um visto: é um cadastro feito pela internet e ligado ao seu passaporte.
## Quanto custa e quanto tempo vale?
Em dezembro de 2026, a ETA custa £20. Ela vale por dois anos ou até o passaporte vencer, o que acontecer primeiro, e permite várias entradas de até seis meses cada uma. O governo britânico avisa que o preço é revisto com frequência, então confira no site oficial antes de pagar.
## Por que Belfast tem regra diferente de Dublin?
Porque Belfast fica na Irlanda do Norte, que faz parte do Reino Unido. Dublin é a capital da República da Irlanda, que é outro país. A fronteira entre os dois não tem posto de imigração, e é comum só perceber a mudança pelas placas em milhas. A regra de entrada vale do mesmo jeito.
## Como provo que moro na Irlanda?
O IRP, o cartão de residência, é o documento mais direto. A orientação britânica também aceita a carteira de motorista irlandesa, o medical card e o National Age Card. Menores de 16 anos normalmente não precisam apresentar prova.
A isenção só vale para viagens dentro da Common Travel Area. Se você for de São Paulo a Londres, por exemplo, precisa da ETA mesmo morando em Dublin.
## E se eu tiver visto ou situação especial?
Este texto cobre o caso mais comum, que é turismo curto com passaporte brasileiro. Se você já teve um visto negado, está com o IRP vencido ou tem outra nacionalidade, confirme no GOV.UK antes de comprar o passeio. A Bora não se responsabiliza por impedimento de entrada.'''),
dict(slug='cliffs-of-moher-em-portugues',titulo='Cliffs of Moher: como visitar em um dia saindo de Dublin',curto='Quanto tempo reservar, o que dá para ver do alto e quais trilhas estão fechadas.',
 desc='Guia dos Cliffs of Moher em português: altura, o que ver, quanto tempo ficar, trilhas fechadas em 2026 e como ir de Dublin e voltar no mesmo dia.',img='moher-verde',alt='A curva dos Cliffs of Moher vista do alto, com grama na borda',passeio='galway',
 fontes=[('Cliffs of Moher: sobre os penhascos','https://www.cliffsofmoher.ie/about-the-cliffs-of-moher/'),("Cliffs of Moher: O'Brien's Tower",'https://www.cliffsofmoher.ie/obriens-tower-at-the-cliffs/'),('Cliffs of Moher: situação das trilhas','https://www.cliffsofmoher.ie/your-visit/beyond-the-cliffs-places-to-see/cliffs-of-moher-coastal-walk/')],
 texto='''**Dá para visitar os Cliffs of Moher saindo de Dublin e voltar no mesmo dia.** Os penhascos ficam no condado de Clare, na costa oeste, e têm 214 metros no ponto mais alto. Reserve duas horas no local e conte com umas três horas e meia de estrada em cada sentido, com parada.
## O que dá para ver lá de cima?
Os penhascos se estendem por cerca de 8 quilômetros. Em dia limpo, você enxerga as Ilhas Aran, a baía de Galway e as montanhas de Connemara. Olhando para o sul, aparecem o Hag's Head e, bem longe, a península de Dingle.
A área é protegida por causa das aves. Até 20 espécies podem ser vistas ali, e os papagaios-do-mar fazem ninho na Goat Island, que você avista da plataforma sul.
## O que é a O'Brien's Tower?
É a torre de pedra na parte mais alta do caminho. Cornelius O'Brien, dono de terras na região, mandou construir em 1835 para que os visitantes tivessem um mirante. A entrada na torre faz parte do ingresso.
## Posso caminhar por toda a borda?
Não. O site oficial informava, em 1º de agosto de 2026, que a trilha sul, até Liscannor e o Hag's Head, estava fechada por segurança. Também não havia acesso a pé vindo de Doolin. Perto do Visitor Centre, um trecho de 800 metros ao norte da O'Brien's Tower estava aberto.
Isso muda, então confira a página oficial antes de ir. E fique sempre do lado de dentro das barreiras: a borda é instável e o vento é forte.
## Qual é a melhor época?
Abril, maio e junho são os meses com mais sol na Irlanda, segundo o Met Éireann. No verão o dia é mais longo e também mais cheio. No inverno há menos gente e mar mais agitado, com menos horas de luz. [Veja a comparação mês a mês](/blog/melhor-epoca-para-visitar-a-irlanda/).
## O que levar?
- Casaco impermeável com capuz, porque o vento vira guarda-chuva
- Tênis com sola que não escorrega
- Água e um lanche
- Celular com bateria cheia
## Como ir sem carro?
O jeito mais simples é ir de excursão. No [passeio da Bora a Galway](/passeios/galway/), o ônibus sai às 7h da Mary Street e chega aos penhascos às 10h45. O ingresso está incluído, e o dia ainda passa pelo Poulnabrone e pelo centro de Galway.'''),
dict(slug='o-que-ver-em-wicklow-em-um-dia',titulo='O que ver em Wicklow em um dia: Powerscourt e Glendalough',curto='Um jardim de 1731, um mosteiro do século VI e dois lagos, a 1 hora de Dublin.',
 desc='Roteiro de 1 dia em Wicklow saindo de Dublin: Jardins de Powerscourt, mosteiro e lagos de Glendalough. O que ver em cada parada e quanto tempo reservar.',img='lago',alt='Lago superior de Glendalough, em Wicklow, entre montanhas verdes',passeio='wicklow',
 fontes=[('Powerscourt: os jardins','https://powerscourt.com/our-garden/'),('Glendalough: a cidade monástica','https://glendalough.ie/heritage/monastic-city/')],
 texto='''**Em um dia em Wicklow dá para ver os Jardins de Powerscourt pela manhã e o vale de Glendalough à tarde.** O condado fica logo ao sul de Dublin, a cerca de 1 hora de estrada, e por isso é o bate-volta mais tranquilo para quem mora na capital.
## O que ver em Powerscourt?
Os jardins têm 47 acres, uns 19 hectares, e a história deles começa em 1731. A National Geographic colocou Powerscourt em terceiro lugar na lista dos melhores jardins do mundo.
- **Jardim italiano:** terraços, estátuas e o Triton Lake, com a montanha Great Sugar Loaf no fundo
- **Jardim japonês:** caminhos em círculos e um pagode, em terreno que era pântano
- **Jardim murado:** um dos trechos mais antigos, com rosas no verão e tulipas na primavera
- **Pepperpot Tower:** uma torrezinha de pedra no meio das árvores
- **Cemitério de animais:** os bichos da família, com lápide e tudo
## O que ver em Glendalough?
Glendalough quer dizer vale dos dois lagos. St Kevin fundou um mosteiro ali no século VI, e as ruínas continuam de pé entre o lago de baixo e o lago de cima.
A torre redonda tem cerca de 30 metros. A catedral é dos séculos XI e XII. A igrejinha com o campanário, conhecida como St Kevin's Kitchen, é do século XII e aparece em quase toda foto do lugar.
Do mosteiro, uma trilha curta leva aos lagos. O de cima é o mais bonito, cercado por paredões de montanha.
## Quanto tempo reservar?
Uma manhã para Powerscourt e o começo da tarde para Glendalough. Se você for por conta própria, confira o horário da última condução antes de sair para a trilha.
## Precisa de preparo físico?
Pouco. Os jardins têm caminhos e escadas, e a trilha até os lagos é curta e quase plana. Leve tênis, porque o chão costuma estar úmido.
## Como ir sem carro?
O [passeio da Bora a Wicklow](/passeios/wicklow/) faz as duas paradas em um dia, com ingresso de Powerscourt incluído e guia brasileiro. A saída é na Mary Street, no centro de Dublin.'''),
dict(slug='giants-causeway-e-belfast-saindo-de-dublin',titulo="Giant's Causeway e Belfast em um dia: vale a pena?",curto='É um dia longo. Veja o que entra nele e para quem a gente recomenda.',
 desc="Vale a pena fazer Giant's Causeway e Belfast em um dia saindo de Dublin? Veja o roteiro, o tempo em cada parada, os documentos e o que fica de fora.",img='colunas',alt="Colunas hexagonais do Giant's Causeway molhadas pelo mar",passeio='belfast',
 fontes=[("UNESCO: Giant's Causeway",'https://whc.unesco.org/en/list/369/'),("National Trust: história do Giant's Causeway",'https://www.nationaltrust.org.uk/visit/northern-ireland/giants-causeway/history-of-giants-causeway'),('National Trust: Carrick-a-Rede','https://www.nationaltrust.org.uk/visit/northern-ireland/carrick-a-rede/index'),('Titanic Belfast: o prédio','https://titanicbelfast.com/explore/about-titanic-belfast/')],
 texto='''**Vale, se você aceita um dia longo.** O passeio cruza a ilha de sul a norte e junta quatro cenários bem diferentes: um litoral de basalto, uma ponte de corda, uma estrada de árvores e uma cidade marcada por conflito. Quem prefere um dia calmo aproveita mais [Wicklow](/passeios/wicklow/).
## O que é o Giant's Causeway?
É uma faixa de cerca de 40 mil colunas de basalto que descem para o mar. Quase todas têm seis lados e parecem cortadas à mão. Foi reconhecido como Patrimônio Mundial da UNESCO em 1986.
As colunas têm pouco menos de 60 milhões de anos. A lava esfriou devagar, encolheu e rachou em formas regulares, como o barro quando seca.
A lenda conta outra história. O gigante Finn McCool teria construído um caminho até a Escócia para enfrentar o rival Benandonner, que fugiu e destruiu a passagem atrás de si.
## Dá para atravessar a ponte de Carrick-a-Rede?
Dá, com ingresso à parte. Pescadores de salmão montaram a primeira ponte em 1755 para chegar à ilhota. Hoje ela fica quase 30 metros acima do mar e cobre um vão de 20 metros. Do estacionamento até ela são cerca de 1 quilômetro a pé, com degraus.
## O que se vê em Belfast?
Os Muros da Paz separam bairros que viveram décadas de conflito, e os murais contam essa história de cada lado. O guia explica o contexto em português.
A última parada é o Titanic Belfast, aberto em 2012, perto de onde o navio foi construído. O prédio tem cerca de 3 mil placas de alumínio, e o ponto mais alto fica 38,5 metros acima da praça. No passeio da Bora, a visita é só por fora.
## Que documento preciso levar?
Passaporte válido, sempre. Quem mora na Irlanda leva também o IRP. Quem está de visita precisa da ETA. [Entenda a regra](/blog/brasileiro-precisa-de-eta-para-belfast/).
## Preciso de libras?
A moeda é a libra. Cartão resolve quase tudo, e um pouco de dinheiro ajuda em compras pequenas.
## Para quem a gente recomenda?
Para quem já conhece Dublin e os Cliffs of Moher, para fãs de Game of Thrones e para quem gosta de história. O [roteiro completo está aqui](/passeios/belfast/).'''),
dict(slug='cliffs-of-moher-wicklow-ou-belfast',titulo='Cliffs of Moher, Wicklow ou Belfast: qual passeio escolher?',curto='Os três lado a lado: destaque, esforço, documentos e com quem combina.',
 desc='Compare os três passeios de 1 dia saindo de Dublin: Cliffs of Moher e Galway, Wicklow ou Belfast. Ingressos, esforço, documentos e com quem cada um combina.',img='doolin',alt='Casas coloridas num campo irlandês ao entardecer',passeio='galway',fontes=[],
 texto='''**Escolha Galway se é a sua primeira viagem, Wicklow se quer um dia leve e Belfast se já conhece Dublin e quer algo diferente.** Os três saem do mesmo lugar, a Mary Street, no centro de Dublin, e voltam no mesmo dia.
| | Wicklow | Galway | Belfast |
| Destaque | Powerscourt e Glendalough | Cliffs of Moher | Giant's Causeway |
| Ingresso incluído | Powerscourt | Cliffs of Moher | Giant's Causeway |
| Esforço | Leve a moderado | Leve | Moderado |
| Moeda | Euro | Euro | Libra |
| Documento | Não é pedido | Não é pedido | Passaporte e IRP ou ETA |
| Combina com | Casais e famílias | Primeira viagem | Quem já viu Dublin |
## Qual é o melhor para a primeira vez na Irlanda?
Galway. É o dia que passa pelos Cliffs of Moher, o lugar que quase todo mundo já viu em foto antes de chegar. O dia termina com duas horas livres numa cidade cheia de música de rua.
## Qual é o melhor para ir com crianças ou com os pais?
Wicklow. A estrada é curta, as caminhadas são pequenas e há jardim, lago e ruína no mesmo dia.
## Qual tem mais história?
Belfast. Os Muros da Paz e os murais são um pedaço recente e difícil da história da ilha, e fazem mais sentido com alguém explicando na sua língua.
## E se eu só tiver um fim de semana?
Faça Galway no sábado e deixe o domingo para Dublin. Dois dias seguidos de estrada cansam, e a capital merece uma caminhada sem hora.
## Posso fazer os três?
Pode, em dias separados. Uma boa ordem é Wicklow, Galway e Belfast, do dia mais curto ao mais longo.'''),
dict(slug='melhor-epoca-para-visitar-a-irlanda',titulo='Qual é a melhor época para visitar a Irlanda?',curto='Os meses com mais sol e menos chuva, com os números do Met Éireann.',
 desc='A melhor época para visitar a Irlanda é de abril a junho: mais sol e menos chuva, segundo o Met Éireann. Compare temperatura, chuva e luz em cada estação.',img='campo',alt='Campos verdes da Irlanda sob um céu com nuvens e sol',passeio='galway',
 fontes=[('Met Éireann: médias climáticas de 1991 a 2020','https://www.met.ie/cms/assets/uploads/2023/09/Irelands-Climate-Averages_1991-2020.pdf')],
 texto='''**De abril a junho.** Maio é o mês com mais sol na Irlanda, com cerca de 191 horas na média nacional, e abril e maio são os meses mais secos do ano. Os dados são do Met Éireann, o serviço de meteorologia do país, para o período de 1991 a 2020.
| Período | Temperatura média | Chuva | Bom para |
| Abril e maio | Amena, subindo | Os meses mais secos: 79 e 82 mm | Penhascos e trilhas |
| Junho | Amena | Muito sol: 173 horas | Dias longos |
| Julho e agosto | Cerca de 15 °C | Variável | Festivais e praia |
| Outubro e novembro | Em queda | Cerca de 130 mm ou mais por mês | Cores do outono |
| Dezembro a fevereiro | De 5 °C a 6 °C | Dezembro é o mais chuvoso: 142 mm | Pubs, luzes e menos gente |
## Faz muito frio na Irlanda?
Menos do que se imagina. A média de janeiro, o mês mais frio, é de 5,3 °C. O que incomoda é a combinação de vento e umidade, e por isso o casaco impermeável vale mais do que o casaco grosso.
## E o verão é quente?
É fresco. Julho tem média de 15,2 °C. Leve uma blusa mesmo em agosto.
## Chove todo dia?
Não, mas chove com frequência e em doses pequenas. Dependendo da região, são de 146 a 228 dias por ano com pelo menos 1 milímetro de chuva. O leste, onde fica Dublin, é bem mais seco do que o oeste, onde ficam os Cliffs of Moher.
## Vale a pena viajar no inverno?
Vale, com expectativa certa. Os lugares ficam mais vazios, o mar cresce e a luz baixa rende fotos bonitas. Em troca, anoitece cedo, e é bom planejar as paradas ao ar livre para o meio do dia.
## O que fazer se chover no dia do passeio?
Ir. Na Irlanda o tempo muda várias vezes no mesmo dia, e os passeios da Bora saem com chuva ou sol. Só um alerta oficial cancela a saída. [Veja o que levar](/blog/o-que-levar-em-um-bate-volta-na-irlanda/).'''),
dict(slug='feriados-na-irlanda-em-2027',titulo='Feriados na Irlanda em 2027 e como aproveitar cada um',curto='As dez datas, os feriadões de três dias e a regra de quem trabalha meio período.',
 desc='Lista dos 10 feriados na Irlanda em 2027, com dia da semana, os fins de semana prolongados e a regra para quem trabalha meio período.',img='temple',alt='Rua do Temple Bar, em Dublin, com pubs coloridos',passeio='galway',
 fontes=[('Citizens Information: feriados','https://www.citizensinformation.ie/en/employment/employment-rights-and-conditions/leave-and-holidays/public-holidays/'),('Office Holidays: Irlanda 2027','https://www.officeholidays.com/countries/ireland/2027')],
 texto='''**A Irlanda tem dez feriados nacionais em 2027, e seis deles caem na segunda-feira.** Com o Ano-Novo numa sexta, são sete fins de semana de três dias sem gastar férias.
| Data | Dia | Feriado |
| 1º de janeiro | Sexta | Ano-Novo |
| 1º de fevereiro | Segunda | St Brigid's Day |
| 17 de março | Quarta | St Patrick's Day |
| 29 de março | Segunda | Segunda de Páscoa |
| 3 de maio | Segunda | Feriado de maio |
| 7 de junho | Segunda | Feriado de junho |
| 2 de agosto | Segunda | Feriado de agosto |
| 25 de outubro | Segunda | Feriado de outubro |
| 25 de dezembro | Sábado | Natal |
| 26 de dezembro | Domingo | St Stephen's Day |
## Sexta-feira Santa é feriado na Irlanda?
Não. Ela cai em 26 de março de 2027, e muitas empresas fecham, mas não é feriado nacional. O feriado da Páscoa é a segunda-feira, 29 de março.
## Quais são os melhores feriadões para viajar?
Maio e junho. São os dois feriados que caem na época mais ensolarada do ano, com dias longos. Uma ideia que funciona é usar o sábado para um passeio de um dia, o domingo para descansar e a segunda para Dublin.
## Trabalho meio período. Tenho direito ao feriado?
Tem, se você trabalhou pelo menos 40 horas nas cinco semanas antes do feriado. Se o feriado cair num dia em que você normalmente trabalha, você recebe por ele. Se cair num dia em que não trabalha, recebe um quinto do pagamento da semana.
## E quando o feriado cai no fim de semana?
Em 2027 isso acontece com o Natal e o St Stephen's Day. O direito ao benefício continua, mas a folga não passa automaticamente para a segunda-feira. Pergunte ao seu empregador como ele vai compensar.
## O transporte funciona?
Funciona com horário reduzido na maior parte dos feriados. Confira com a empresa de ônibus ou trem antes de sair.'''),
dict(slug='dark-hedges-game-of-thrones',titulo='Dark Hedges: a estrada de Game of Thrones na Irlanda do Norte',curto='O túnel de árvores está diminuindo. Veja a história e como visitar com cuidado.',
 desc='Onde ficam as Dark Hedges, a Estrada do Rei de Game of Thrones, quantas árvores restam, por que elas estão caindo e como visitar saindo de Dublin.',img='hedges',alt='As Dark Hedges com os galhos fechados sobre a estrada',passeio='belfast',
 fontes=[('Causeway Coast and Glens Heritage Trust: Dark Hedges','https://ccght.org/project/the-dark-hedges/'),('Wikipedia: Dark Hedges','https://en.wikipedia.org/wiki/Dark_Hedges')],
 texto='''**As Dark Hedges são uma avenida de faias antigas na Bregagh Road, no condado de Antrim, na Irlanda do Norte.** A estrada apareceu em Game of Thrones como a Estrada do Rei e virou um dos lugares mais fotografados da ilha.
## Quem plantou as árvores?
A família Stuart. James Stuart construiu a casa Gracehill por volta de 1775, e mais de 150 faias foram plantadas ao longo da entrada para impressionar quem chegava. Os galhos cresceram até se fechar por cima da estrada.
## Quantas árvores ainda existem?
Menos a cada ano. Eram 94 numa contagem de 2014 e 86 em 2023. O Causeway Coast and Glens Heritage Trust, que cuida da área, registra a perda de 13 desde novembro de 2023, entre cortes por segurança e tempestades.
As faias já passaram da idade em que crescem com força, e por isso quebram com facilidade. Quem quer ver o túnel ainda cheio faz bem em não adiar muito.
## Como visitar com cuidado?
- Não ande embaixo das árvores durante ou logo depois de ventania
- Não suba nos troncos nem nas raízes
- Siga a pé: a estrada está fechada para carros desde outubro de 2017
- Se for de carro, use o estacionamento do Dark Hedges Estate, a dois minutos de caminhada
## Qual é o melhor horário para fotos?
Cedo ou no fim da tarde, com a luz baixa entrando pelos lados. No meio do dia há mais gente na estrada e o contraste é duro.
## Como chegar saindo de Dublin?
As Dark Hedges ficam perto da costa norte, no meio do campo. No [passeio da Bora a Belfast](/passeios/belfast/), elas entram depois do Giant's Causeway, no mesmo dia. Lembre de levar [o documento certo](/blog/brasileiro-precisa-de-eta-para-belfast/).'''),
dict(slug='o-que-levar-em-um-bate-volta-na-irlanda',titulo='O que levar em um bate-volta na Irlanda',curto='A lista curta que resolve chuva, vento e um dia inteiro fora de casa.',
 desc='O que levar em um passeio de 1 dia na Irlanda: roupa em camadas, casaco impermeável, calçado, documentos para Belfast e o que é melhor deixar em casa.',img='chuva',alt='Pessoa com guarda-chuva numa rua molhada de Dublin',passeio='wicklow',
 fontes=[('Met Éireann: médias climáticas de 1991 a 2020','https://www.met.ie/cms/assets/uploads/2023/09/Irelands-Climate-Averages_1991-2020.pdf'),('Cliffs of Moher: segurança nas trilhas','https://www.cliffsofmoher.ie/your-visit/beyond-the-cliffs-places-to-see/cliffs-of-moher-coastal-walk/')],
 texto='''**Leve um casaco impermeável com capuz, roupa em camadas, tênis que não escorrega, água, um lanche e o celular carregado.** Isso cabe numa mochila pequena e resolve quase qualquer dia na Irlanda, do inverno ao verão.
## Que roupa usar?
Três camadas finas funcionam melhor do que uma grossa. Comece com uma camiseta, ponha uma blusa por cima e termine com o casaco impermeável. O tempo muda várias vezes no dia, e assim você tira e põe sem carregar peso.
- **De novembro a março:** acrescente gorro, luva e uma meia mais quente
- **De abril a outubro:** leve óculos escuros e protetor solar, além do casaco
## Guarda-chuva ajuda?
Na cidade, sim. Nos penhascos, não. O vento da costa dobra o guarda-chuva na primeira rajada, e as duas mãos livres são mais úteis perto da borda.
## Que calçado é melhor?
Tênis de caminhada ou bota leve, com sola de borracha. As pedras do Giant's Causeway ficam lisas quando molham, e a trilha de Glendalough costuma ter lama.
## Que documentos levar?
Para Wicklow e Galway, um documento de identidade já basta. Para Belfast, leve o passaporte e o IRP, ou a ETA se você está de visita. [Veja a regra completa](/blog/brasileiro-precisa-de-eta-para-belfast/).
## E comida?
Os passeios da Bora têm parada para almoço, que não está incluído. Leve água e algo para a estrada, principalmente se você enjoa de estômago vazio.
## O que deixar em casa?
Mala grande, salto e chapéu solto. A mala não cabe no compartimento do ônibus, e o chapéu vai parar no Atlântico.'''),
]
CREDITOS='''Fotos das paisagens: Unsplash e Pexels, com licença gratuita para uso comercial. As fotos com o selo Bora são de passageiros e da equipe, nos nossos passeios.'''
