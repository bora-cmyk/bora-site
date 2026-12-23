#!/usr/bin/env python3
"""Gera as páginas do site da Bora a partir de conteudo.py. Uso: python3 fontes/gerar.py"""
import json,re,html,math,os
from urllib.parse import quote
from conteudo import *
RAIZ=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG=json.load(open(RAIZ+'/fontes/img.json'));ROTAS=json.load(open(RAIZ+'/fontes/rotas.json'))
SITE='https://bora.ie';WA='353834006254';ORDEM=['wicklow','galway','belfast']
MESES='janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro'.split()
e=lambda s:html.escape(s,quote=True)
def data_pt(d): a,m,x=d.split('-');return f'{int(x)} de {MESES[int(m)-1]} de {a}'
def wa(m): return f'https://wa.me/{WA}?text={quote(m)}'
def indicar(m): return f'https://wa.me/?text={quote(m)}'
IC='<svg class="ic" viewBox="0 0 24 24" aria-hidden="true"><path d="M17.5 14.4c-.3-.1-1.7-.8-2-.9-.3-.1-.5-.1-.7.1-.2.3-.7.9-.9 1.1-.2.2-.3.2-.6.1-1.5-.7-2.5-1.3-3.5-3-.3-.5.3-.4.8-1.4.1-.2 0-.4 0-.5 0-.1-.7-1.6-.9-2.2-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.3 5.2 4.6 2 .8 2.7.9 3.7.8.6-.1 1.7-.7 2-1.4.2-.6.2-1.2.2-1.4-.1-.1-.3-.2-.6-.3M12 2a10 10 0 0 0-8.6 15l-1.4 5 5.2-1.3A10 10 0 1 0 12 2"/></svg>'
def src(n,w): return f'/a/img/{n}-{w}.webp'
def fonte(n): return ', '.join(f'{src(n,w)} {w}w' for w in IMG[n][2])
def pic(n,alt,sizes='100vw',cls='',extra='loading="lazy" decoding="async"'):
    w,h,ws=IMG[n];return f'<img{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} src="{src(n,ws[len(ws)//2])}" srcset="{fonte(n)}" sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}" {extra}>'
def curva(l):
    d=f'M{l[0][0]} {l[0][1]}'
    for i in range(len(l)-1):
        a,b,c,f=l[max(i-1,0)],l[i],l[i+1],l[min(i+2,len(l)-1)]
        d+=f'C{b[0]+(c[0]-a[0])/6:.1f} {b[1]+(c[1]-a[1])/6:.1f} {c[0]-(f[0]-b[0])/6:.1f} {c[1]-(f[1]-b[1])/6:.1f} {c[0]} {c[1]}'
    return d
def frac(l):
    s=[0]
    for a,b in zip(l,l[1:]): s.append(s[-1]+math.dist(a,b))
    return [round(x/s[-1],4) for x in s]
def pino(p,r): return f'<circle cx="{p[0]}" cy="{p[1]}" r="{r}" fill="var(--azul)" stroke="#fff" stroke-width="{r*.42:.1f}"/>'
def tx(p,s,dx,dy,anc='start',cls=''): return f'<text x="{p[0]+dx:.0f}" y="{p[1]+dy:.0f}" text-anchor="{anc}"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>{s}</text>'
def ld(*o): return ''.join('<script type="application/ld+json">'+json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')+'</script>' for x in o)
AG={'@type':'TravelAgency','@id':SITE+'/#bora','name':'Bora Tours','alternateName':'Bora','url':SITE+'/','logo':SITE+'/a/img/logo-480.webp','image':SITE+'/a/img/compartilhar.jpg','telephone':'+353 83 400 6254','email':'bora@bora.ie','description':'Passeios de 1 dia pela Irlanda com guia brasileiro, em português, saindo do centro de Dublin.','areaServed':['Dublin','Irlanda','Irlanda do Norte'],'knowsLanguage':['pt-BR','en'],'address':{'@type':'PostalAddress','streetAddress':'Mary Street','addressLocality':'Dublin 1','addressCountry':'IE'},'sameAs':['https://www.instagram.com/boratours_ie/','https://www.facebook.com/BoraTours.IE']}
def migalhas(*p): return {'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':n,'item':SITE+u} for i,(n,u) in enumerate(p)]}
PIXEL=r"""<script>window.fbq||(function(f,n){n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[]})(window);fbq('init','779348625264706');fbq('track','PageView');/^(localhost|127\.0\.0\.1|)$/.test(location.hostname)||addEventListener('load',function(){setTimeout(function(){var t=document.createElement('script');t.async=!0;t.src='https://connect.facebook.net/en_US/fbevents.js';document.head.appendChild(t)},1200)})</script>"""
def topo(foto,home):
    b='' if home else '/'
    return f'''<a class="pular" href="#conteudo">Ir para o conteúdo</a>
<header class="topo{' sobre-foto' if foto else ''}" id="nav"><div class="larg">
  <a class="marca" href="/" aria-label="Bora Tours, página inicial"><img class="cor" src="{src('logo',300)}" width="1200" height="427" alt="Bora Tours"><img class="branca" src="{src('logo-branca',300)}" width="1200" height="427" alt=""></a>
  <button class="abre" type="button" aria-expanded="false" aria-controls="navlinks">Menu</button>
  <div class="links" id="navlinks">
    <a href="{b}#agenda">Datas</a>
    <a href="{b}#tours">Passeios</a>
    <a href="/guia/">Guia da Irlanda</a>
    <a href="#blog" data-blog>Blog</a>
    <a href="{b}#grupos">Grupos</a>
    <a href="{b}#sobre">Sobre</a>
    <a class="bt claro" href="{e(wa('Oi Bora! Quero saber mais sobre os tours 😊'))}" target="_blank" rel="noopener">{IC}Falar no WhatsApp</a>
  </div>
</div></header>'''.replace('href="#blog" data-blog','href="#blog"' if home else 'href="/blog/"')
def rodape():
    t=''.join(f'<li><a href="/passeios/{k}/">{CARONA[k]["titulo"]}</a></li>' for k in ORDEM)
    return f'''<footer class="pe"><div class="larg">
  <div class="pe-marca"><img src="{src('logo-branca',480)}" width="1200" height="427" alt="Bora Tours" loading="lazy"><p>Passeios de 1 dia pela Irlanda em português, saindo do The Church, na Mary Street, Dublin 1.</p></div>
  <nav aria-label="Passeios"><h2>Passeios</h2><ul>{t}<li><a href="/guia/">Guia da Irlanda</a></li></ul></nav>
  <nav aria-label="A Bora"><h2>A Bora</h2><ul><li><a href="/#sobre">Nossa história</a></li><li><a href="/#grupos">Grupos privados</a></li><li><a href="/blog/">Blog</a></li><li><a href="/#faq">Dúvidas</a></li></ul></nav>
  <nav aria-label="Contato"><h2>Contato</h2><ul><li><a href="{e(wa('Oi Bora! Tenho uma dúvida 😊'))}" target="_blank" rel="noopener">WhatsApp</a></li><li><a href="https://instagram.com/boratours_ie" target="_blank" rel="noopener">Instagram</a></li><li><a href="https://facebook.com/BoraTours.IE" target="_blank" rel="noopener">Facebook</a></li><li><a href="mailto:bora@bora.ie">bora@bora.ie</a></li></ul></nav>
  <p class="pe-fim">© 2026 Bora® <a href="/termos/">Termos e Condições</a> <a href="/cancelamento/">Política de Cancelamento</a></p>
  <p class="pe-fotos">{CREDITOS}</p>
</div></footer>
<aside aria-label="Contato rápido"><a class="zap" href="{e(wa('Oi Bora! Quero saber mais sobre os tours 😊'))}" target="_blank" rel="noopener" aria-label="Falar com a Bora no WhatsApp">{IC}</a></aside>
<dialog id="janela" aria-labelledby="jan-t"><button class="fecha" type="button" aria-label="Fechar">×</button><div id="jan"></div></dialog>'''
def pagina(cam,title,desc,corpo,dados,foto=False,pre='',og='compartilhar.jpg',tipo='website',cls='',robos='index, follow, max-image-preview:large, max-snippet:-1'):
    u=SITE+cam;home=cam=='/'
    h=f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{robos}">
<link rel="canonical" href="{u}">
<link rel="icon" type="image/png" href="/guia/ico.png">
<meta name="theme-color" content="#013322">
<meta property="og:type" content="{tipo}"><meta property="og:locale" content="pt_BR"><meta property="og:site_name" content="Bora Tours">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{u}">
<meta property="og:image" content="{SITE}/a/img/{og}"><meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/a/f/sofia.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/a/f/hanken.woff2" as="font" type="font/woff2" crossorigin>
{pre}<link rel="stylesheet" href="/a/css/site.css">
<script>document.documentElement.classList.add('js')</script>
{ld(*dados)}
{PIXEL}
</head>
<body{f' class="{cls}"' if cls else ''}>
{topo(foto,home)}
<main id="conteudo">
{corpo}
</main>
{rodape()}
<script src="/a/js/dados.js" defer></script><script src="/a/js/gsap.min.js" defer></script><script src="/a/js/ScrollTrigger.min.js" defer></script><script src="/a/js/site.js" defer></script>
</body>
</html>
'''
    assert '—' not in h and '–' not in h,cam
    p=RAIZ+cam+('index.html' if cam.endswith('/') else '');os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'w').write(h)
def saida(k,t):
    return f'''<li class="saida" data-destino="{k}"><h3><a href="/passeios/{k}/">{t['nome']}</a></h3><p>{t['rota']}</p><p class="estado">Próxima data em definição</p>
    <div class="acoes"><button class="bt" type="button" data-interesse="{k}">Quero ser avisado</button><a class="bt vazado" href="{e(indicar(f"Olha esse passeio da Bora: {t['titulo']} ({t['rota']})! 🇮🇪 {SITE}/passeios/{k}/"))}" target="_blank" rel="noopener">{IC}Indicar</a></div></li>'''
def duvidas(l): return ''.join(f'<details><summary>{e(q)}</summary><p>{a}</p></details>' for q,a in l)
def cartao(p,sizes='(max-width:700px) 92vw, 30vw',h='h3'): return f'<article class="post"><a href="/blog/{p["slug"]}/">{pic(p["img"],p["alt"],sizes)}<{h}>{p["titulo"]}</{h}><p>{p["curto"]}</p></a></article>'
def P(s): return next(p for p in POSTS if p['slug']==s)

# ---------- página inicial
R=ROTAS['ilha'];q=R['pontos'];dub=R['dublin'][0]
bel=lambda r:[r['belfast'][i] for i in [*range(10),11,12,10,9,8,7,6]]
cam={'wicklow':R['wicklow'],'galway':R['galway'],'belfast':bel(R)}
ilha=f'<svg viewBox="0 0 1000 1160" role="img" aria-label="Mapa da Irlanda em relevo, com o norte em cima. Os trajetos saem de Dublin para Wicklow, ao sul, Galway, a oeste, e Calçada dos Gigantes, ao norte.">'
for k in ORDEM: ilha+=f'<g class="trajeto" data-t="{k}"><path class="pt" d="{curva(cam[k])}"/><path class="sb" pathLength="1" d="{curva(cam[k])}"/><path class="ln" pathLength="1" d="{curva(cam[k])}"/></g>'
ilha+=f'<g class="alvo" data-t="wicklow">{pino(q[0],11)}{tx(q[0],"Glendalough",-20,8,"end","dentro")}</g><g class="alvo" data-t="galway">{pino(q[1],11)}{pino(q[2],9)}{tx(q[1],"Cliffs of Moher",-20,8,"end")}{tx(q[2],"Galway",-4,-20,"start","dentro")}</g><g class="alvo" data-t="belfast">{pino(q[3],11)}{pino(q[4],9)}{tx(q[3],"Calçada dos Gigantes",30,-34,"middle")}{tx(q[4],"Belfast",-18,6,"end","dentro")}</g>'
ilha+=pino(dub,14)+tx(dub,'Dublin',34,10)+'</svg>'
passos_ilha=''.join(f'<li data-t="{k}"><h3><button type="button" aria-expanded="true" aria-controls="il-{k}">{CARONA[k]["nome"]}</button></h3><div class="corpo" id="il-{k}"><p>{CARONA[k]["mapa"]}</p><a class="bt verde" href="/passeios/{k}/">Ver o dia em {CARONA[k]["nome"]}</a></div></li>' for k in ORDEM)
paineis=''.join(f'<a href="/passeios/{k}/" style="--vt:foto-{k}">{pic(t["capa"] if k!="belfast" else "titanic",t["capa_alt"] if k!="belfast" else "O prédio do Titanic Belfast atrás de um barco no cais","(max-width:760px) 62vw, 45vw",extra=f"loading={chr(34)}lazy{chr(34)} decoding={chr(34)}async{chr(34)} style={chr(34)}object-position:{p}{chr(34)}")}<div><h3>{t["nome"]}</h3><p>{t["curto"]}</p></div></a>' for k,t,p in [('wicklow',CARONA['wicklow'],'60% 82%'),('galway',CARONA['galway'],'38% 50%'),('belfast',CARONA['belfast'],'30% 50%')])
ALT=['Grupo de brasileiros com a bandeira do Brasil nos Cliffs of Moher','Casal tirando selfie no mirante dos Cliffs of Moher','Duas passageiras olhando os Cliffs of Moher','Passageiras com um cervo num gramado cercado por montanhas','Grupo da Bora com a bandeira do Brasil nas montanhas','Três amigos pulando na grama dos Cliffs of Moher','Passageiros da Bora reunidos com a bandeira do Brasil']
insta=''.join(f'<a href="https://instagram.com/boratours_ie" target="_blank" rel="noopener"><img src="/a/img/bora-{i+1}.webp" width="600" height="600" alt="{a}" loading="lazy" decoding="async"></a>' for i,a in enumerate(ALT))
TAB=[('Ingresso incluído',['Powerscourt','Cliffs of Moher',"Giant's Causeway"]),('Caminhada',['Leve a moderada','Leve','Moderada']),('Combina com',[CARONA[k]['combina'] for k in ORDEM]),('Game of Thrones',['Não','Não','Sim, nas Dark Hedges']),('Documento',['Nenhum especial','Nenhum especial','Passaporte e IRP ou ETA'])]
tabela='<table><thead><tr><td></td>'+''.join(f'<th scope="col"><a href="/passeios/{k}/">{CARONA[k]["nome"]}</a></th>' for k in ORDEM)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{a}</th>'+''.join(f'<td data-n="{CARONA[k]["nome"]}">{x}</td>' for k,x in zip(ORDEM,b))+'</tr>' for a,b in TAB)+'</tbody></table>'
def guia_bloco(tit,nivel='h2'):
    return f'''<section class="guia" aria-label="Guia digital da Irlanda"><div class="larg"><div class="livro">{pic('guia-howth','','(max-width:820px) 40vw, 20vw','pagina')}{pic('capa-guia','','(max-width:820px) 46vw, 24vw','capa-livro')}</div><div><{nivel}>{tit}</{nivel}><p>O guia Bora Explorar a Irlanda tem 20 roteiros saindo de Dublin sem carro: qual trem ou ônibus pegar, quanto gastar e como voltar. São 112 páginas em PDF, em português.</p><div class="acoes"><a class="bt" href="/guia/">Conhecer o guia por €19,90</a><a class="bt vazado" href="/guia/#amostra">Ler um roteiro grátis</a></div></div></div></section>'''
home=f'''<section class="abre-site" id="topo">
  <picture><source media="(max-width:820px), (max-aspect-ratio:1/1)" srcset="{fonte('moher-cel')}" sizes="60vw">{pic('moher',"Os Cliffs of Moher com a torre O'Brien's Tower no alto",'104vw','fundo','fetchpriority="high"')}</picture>
  <div class="sombra"></div>
  <h1><span class="l1"><span>A Irlanda</span></span> <span class="l2"><span>em português.</span></span></h1>
  <picture><source media="(max-width:820px), (max-aspect-ratio:1/1)" srcset="data:image/gif;base64,R0lGODlhAQABAAAAACwAAAAAAQABAAA="><img class="frente" src="{src('moher-frente',1600)}" srcset="{fonte('moher-frente')}" sizes="104vw" width="2084" height="2200" alt=""></picture>
  <div class="chamada"><p>Passeios de 1 dia saindo de Dublin, com guia brasileiro do começo ao fim.</p><a class="bt" href="#tours">Escolher meu passeio</a></div>
</section>
<section class="ilha" id="mapa"><div class="palco"><div class="larg">
  <div class="mapa">{pic('ilha','','(max-width:820px) 62vw, 62vw')}{ilha}</div>
  <div class="lista"><h2>Sai de Dublin, volta no mesmo dia</h2><ol>{passos_ilha}</ol></div>
</div></div></section>
<section class="escolha" id="tours"><h2 class="larg">Qual Irlanda você quer ver primeiro?</h2><div class="paineis">{paineis}</div></section>
<section class="agenda" id="agenda"><div class="larg">
  <div class="cab"><h2>Próximas saídas</h2><p id="agenda-txt">As datas de 2027 estão sendo definidas. Deixe seu contato e saiba primeiro quando abrir.</p><div class="filtros" id="filtros" role="group" aria-label="Filtrar por destino" hidden></div></div>
  <ol id="saidas">{''.join(saida(k,CARONA[k]) for k in ORDEM)}</ol>
  <div class="embarque" id="como"><h3>Como funciona</h3><ol><li><b>Escolha a data</b> e o destino aqui no site.</li><li><b>Pague com cartão</b> pela Stripe. O voucher vai para o seu email.</li><li><b>Chegue 15 minutos antes</b> ao <a href="https://maps.google.com/?q=The+Church+Bar+Mary+Street+Dublin" target="_blank" rel="noopener">The Church, na Mary Street</a>.</li></ol></div>
</div></section>
{guia_bloco("Dá para ir por conta própria também")}
<section class="hedges">{pic('hedges','As Dark Hedges, túnel de faias na Irlanda do Norte','(max-width:760px) 62vw, 100vw')}<div class="larg"><h2>Caminhe pela Estrada do Rei</h2><p>As Dark Hedges, de Game of Thrones, estão no nosso dia em Belfast.</p><a class="bt" href="/passeios/belfast/">Ver o dia em Belfast</a></div></section>
<section class="gente" id="porque"><div class="larg">
  <h2>Vai sozinho, volta com amigos.</h2>
  {pic('pulo','Três passageiros da Bora pulando com os braços para cima','(max-width:820px) 62vw, 60vw','pulo')}
  <dl><div><dt>Guia brasileiro</dt><dd>A história, a piada e o aviso de segurança na sua língua, o dia inteiro.</dd></div><div><dt>WiFi no ônibus</dt><dd>Grátis, com ar-condicionado e poltrona confortável.</dd></div><div><dt>Embarque no centro</dt><dd>Na Mary Street, a 2 minutos da Luas Jervis.</dd></div><div><dt>Gente no WhatsApp</dt><dd>Antes, durante e depois do passeio, uma pessoa responde.</dd></div></dl>
</div></section>
<section class="insta" id="instagram"><div class="larg"><h2>Quem já foi com a Bora</h2><a class="bt verde" href="https://instagram.com/boratours_ie" target="_blank" rel="noopener">Seguir @boratours_ie</a></div><div class="fotos">{insta}</div></section>
<section class="compara" id="compara"><div class="larg"><h2>Qual combina com você</h2>{tabela}</div></section>
<section class="grupos" id="grupos"><div class="larg"><div><h2>Um ônibus só para a sua turma</h2><p>Escola de inglês, aniversário, igreja, empresa ou a família que veio do Brasil. Vocês escolhem o destino, o dia e o horário, e a gente leva um guia brasileiro só para o grupo.</p><a class="bt" href="{e(wa('Oi! Quero um orçamento de tour privado pra minha turma 🚌'))}" target="_blank" rel="noopener">{IC}Pedir orçamento</a></div><img src="/a/img/bora-5.webp" width="600" height="600" alt="Grupo de passageiros da Bora com a bandeira do Brasil numa estrada de montanha" loading="lazy"></div></section>
<section class="sobre" id="sobre">{pic('lago','Lago de Glendalough, em Wicklow, com as montanhas ao fundo','(max-width:820px) 62vw, 50vw')}<div><h2>Ninguém devia perder a Irlanda por causa do idioma</h2><p>A Bora nasceu dessa certeza. A gente vive aqui há mais de uma década e conhece as estradas, os mirantes e as histórias que fazem uma viagem virar lembrança.</p><p>Cada passeio é pensado para quem veio do Brasil: na sua língua, no seu ritmo e com alguém que entende de onde você veio.</p></div></section>
<section class="blog" id="blog"><div class="larg"><h2>Antes de ir, leia</h2><div class="posts">{cartao(P('brasileiro-precisa-de-eta-para-belfast'),'(max-width:700px) 92vw, 60vw')}{cartao(P('cliffs-of-moher-em-portugues'))}{cartao(P('feriados-na-irlanda-em-2027'))}</div><a class="bt verde" href="/blog/">Ver todos os artigos</a></div></section>
<section class="faq" id="faq"><div class="larg"><div><h2>Perguntas que todo mundo faz</h2><p>Não achou a sua?</p><a class="bt verde" href="{e(wa('Oi Bora! Tenho uma pergunta que não estava no site 😊'))}" target="_blank" rel="noopener">{IC}Perguntar no WhatsApp</a></div><div class="lst">{duvidas(FAQ)}</div></div></section>
<section class="fim" id="news"><div class="larg"><div><h2>Datas novas chegam primeiro no email</h2><form id="newsForm" novalidate><label>Seu nome<input type="text" id="newsNome" autocomplete="given-name"></label><label>Seu email<input type="email" id="newsEmail" autocomplete="email" required></label><button class="bt" type="submit">Entrar na lista</button><p class="aviso" id="newsOk" role="status"></p></form></div><div id="share"><h2>Conhece alguém que ia amar isso?</h2><p>Mande a Bora para aquele amigo que ainda não conhece a Irlanda direito.</p><a class="bt vazado" data-site href="{e(indicar('Achei massa esse tour pela Irlanda em português! 🇧🇷🇮🇪 Dá uma olhada na Bora: '+SITE))}" target="_blank" rel="noopener">{IC}Compartilhar no WhatsApp</a></div></div></section>'''
pagina('/','Passeios na Irlanda em português, saindo de Dublin | Bora Tours','Passeios de 1 dia pela Irlanda com guia brasileiro, saindo do centro de Dublin: Cliffs of Moher e Galway, Wicklow e Belfast. Ingressos e WiFi incluídos.',home,
 [{'@context':'https://schema.org','@graph':[AG,{'@type':'WebSite','@id':SITE+'/#site','url':SITE+'/','name':'Bora Tours','inLanguage':'pt-BR','publisher':{'@id':SITE+'/#bora'}},{'@type':'FAQPage','inLanguage':'pt-BR','mainEntity':[{'@type':'Question','name':a,'acceptedAnswer':{'@type':'Answer','text':re.sub('<[^>]+>','',b)}} for a,b in FAQ]}]}],True,
 f'<link rel="preload" as="image" imagesrcset="{fonte("moher")}" imagesizes="104vw" media="(min-width:821px) and (min-aspect-ratio:1/1)" fetchpriority="high"><link rel="preload" as="image" imagesrcset="{fonte("moher-cel")}" imagesizes="60vw" media="(max-width:820px)" fetchpriority="high">\n',cls='inicio')

# ---------- passeios
ROT={'wicklow':[(0,'Dublin',20,8,'start'),(3,'Powerscourt',22,8,'start'),(6,'Glendalough',-22,8,'end')],
'galway':[(0,'Dublin',18,34,'middle'),(4,'Athlone',0,-22,'middle'),(10,'Cliffs of Moher',14,40,'middle'),(12,'Poulnabrone',20,22,'start'),(16,'Galway',-6,-22,'middle')],
'belfast':[(0,'Dublin',22,8,'start'),(11,'Calçada dos Gigantes',-16,-18,'middle'),(12,'Dark Hedges',22,14,'start'),(16,'Belfast',22,8,'start')]}
for k in ORDEM:
    t=CARONA[k];svgs='';fr=[]
    for f in 'dm':
        r=ROTAS[f'{k}-{f}'];l=bel(r) if k=='belfast' else r[k];w,h=(2000,1200) if f=='d' else (900,1100);z=1 if f=='d' else .95
        fr.append(frac(l));c=curva(l)
        s=f'<svg class="v{f}" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><path class="pt" d="{c}"/><path class="sb" pathLength="1" d="{c}"/><path class="ln" pathLength="1" d="{c}"/>'
        for i,n,dx,dy,an in ROT[k]: s+=f'<g data-f="{fr[-1][i]}">{pino(l[i],13 if i else 16)}{tx(l[i],n,dx,dy,an)}</g>'
        svgs+=s+f'<circle class="onibus" r="15" fill="var(--ouro)" stroke="#013322" stroke-width="5" cx="{l[0][0]}" cy="{l[0][1]}"/></svg>'
    n=len(t['passos']);li=''
    for j,(hr,nm,txt,im,al,ix) in enumerate(t['passos']):
        fd,fm=[1 if j==n-1 else x[ix] for x in fr]
        li+=f'<li data-d="{fd}" data-m="{fm}"><p class="hora">{hr}</p><h3>{nm}</h3><p>{txt}</p>{pic(im,al,"(max-width:999px) 88vw, 420px") if im else ""}</li>'
    corpo=f'''<section class="capa" style="--vt:foto-{k}">{pic(t['capa'],t['capa_alt'],'(max-width:760px) 62vw, 100vw',extra=f'fetchpriority="high" style="object-position:{t["capa_pos"]}"')}<div class="larg"><h1>{t['h1']}</h1><a class="bt" href="#datas">Ver datas</a></div></section>
<section class="resumo"><div class="larg"><p class="lide">{t['resumo']}</p><dl>{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in t['fatos'])}</dl></div></section>
<section class="rota rota-{k}" id="roteiro" aria-label="Roteiro hora a hora"><div class="chao"><picture><source media="(min-width:1000px) and (min-aspect-ratio:29/20)" srcset="{fonte(f'rota-{k}')}" sizes="100vw"><img src="{src(f'rota-{k}-cel',900)}" width="900" height="1100" alt="Mapa em relevo do trajeto de Dublin até {t['nome']}, com o norte em cima" loading="lazy"></picture>{svgs}</div><div class="dia"><h2>O dia, parada por parada</h2><ol>{li}</ol><p class="nota">Horários e ordem são estimativas e podem mudar com trânsito, clima ou lotação. O traçado no mapa é aproximado.</p></div></section>
<section class="inclui"><div class="larg"><div><h2>Está incluído</h2><ul>{''.join(f'<li>{x}</li>' for x in t['inclui'])}</ul></div><div><h2>Fica por sua conta</h2><ul class="nao">{''.join(f'<li>{x}</li>' for x in t['fora'])}</ul></div></div></section>
<section class="agenda" id="datas"><div class="larg"><div class="cab"><h2>Quando sai</h2><p id="agenda-txt">A próxima data está sendo definida. Deixe seu contato e saiba primeiro quando abrir.</p></div><ol id="saidas" data-so="{k}">{saida(k,t)}</ol></div></section>
<section class="faq"><div class="larg"><div><h2>Dúvidas sobre este dia</h2><a class="bt verde" href="{e(wa(f"Oi! Quero saber mais sobre o {t['titulo']} 🚌"))}" target="_blank" rel="noopener">{IC}Perguntar no WhatsApp</a></div><div class="lst">{duvidas(t['perg'])}</div></div></section>
{guia_bloco("Prefere montar o seu próprio dia?")}
<section class="outros"><h2 class="larg">Ou escolha outro lado da ilha</h2><div class="paineis dois">{''.join(f'<a href="/passeios/{o}/" style="--vt:foto-{o}">{pic(CARONA[o]["capa"],CARONA[o]["capa_alt"],"(max-width:760px) 62vw, 50vw")}<div><h3>{CARONA[o]["nome"]}</h3><p>{CARONA[o]["curto"]}</p></div></a>' for o in ORDEM if o!=k)}</div></section>'''
    u=f'/passeios/{k}/'
    pagina(u,t['title'],t['desc'],corpo,[{'@context':'https://schema.org','@graph':[AG,{'@type':'TouristTrip','@id':SITE+u+'#passeio','name':t['titulo'],'description':t['desc'],'url':SITE+u,'image':SITE+src(t['capa'],IMG[t['capa']][2][-1]),'inLanguage':'pt-BR','touristType':'Brasileiros e falantes de português na Irlanda','provider':{'@id':SITE+'/#bora'},'itinerary':{'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':i+1,'item':{'@type':'Place','name':n[1]}} for i,n in enumerate(ROT[k][1:])]}},{'@type':'FAQPage','inLanguage':'pt-BR','mainEntity':[{'@type':'Question','name':a,'acceptedAnswer':{'@type':'Answer','text':re.sub('<[^>]+>','',b)}} for a,b in t['perg']]}]},migalhas(('Início','/'),(t['nome'],u))],True,cls=f'passeio p-{k}',og=f'{t["capa"]}-{[w for w in IMG[t["capa"]][2] if w<=1100][-1]}.webp')

# ---------- blog
def inl(s): return re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',re.sub(r'\[(.+?)\]\((.+?)\)',r'<a href="\2">\1</a>',s))
def artigo(t):
    o='';L=t.strip().split('\n');i=0;pri=True
    while i<len(L):
        l=L[i]
        if l.startswith('## '):
            o+=f'<h2>{inl(l[3:])}</h2>'
        elif l.startswith('- '):
            o+='<ul>'
            while i<len(L) and L[i].startswith('- '): o+=f'<li>{inl(L[i][2:])}</li>';i+=1
            o+='</ul>';continue
        elif l.startswith('| '):
            T=[]
            while i<len(L) and L[i].startswith('| '): T.append([c.strip() for c in L[i].strip()[1:-1].split('|')]);i+=1
            o+='<div class="tab" tabindex="0" role="region" aria-label="Tabela"><table><thead><tr>'+''.join(f'<th scope="col">{inl(c)}</th>' if c else '<td></td>' for c in T[0])+'</tr></thead><tbody>'+''.join('<tr>'+f'<th scope="row">{inl(r[0])}</th>'+''.join(f'<td>{inl(c)}</td>' for c in r[1:])+'</tr>' for r in T[1:])+'</tbody></table></div>';continue
        else: o+=f'<p{" class=lide" if pri else ""}>{inl(l)}</p>';pri=False
        i+=1
    return o
for p in POSTS:
    u=f'/blog/{p["slug"]}/';t=CARONA[p['passeio']]
    out=[x for x in POSTS if x is not p];out=sorted(out,key=lambda x:x['passeio']!=p['passeio'])[:3]
    fo=f'<section class="fontes"><h2>Fontes</h2><ul>{"".join(f"<li><a href={chr(34)}{b}{chr(34)} target={chr(34)}_blank{chr(34)} rel={chr(34)}noopener{chr(34)}>{a}</a></li>" for a,b in p["fontes"])}</ul></section>' if p['fontes'] else ''
    corpo=f'''<article class="artigo"><header class="larg"><h1>{p['titulo']}</h1><p class="quem">Por Equipe Bora. Atualizado em <time datetime="{DATA}">{data_pt(DATA)}</time>.</p></header>
<figure>{pic(p['img'],p['alt'],'(max-width:760px) 62vw, 100vw',extra='fetchpriority="high"')}</figure><div class="texto">{artigo(p['texto'])}{fo}</div>
<aside class="convite"><div class="larg"><h2>{t['h1']}</h2><p>{t['curto']}, com guia brasileiro e saída do centro de Dublin.</p><a class="bt" href="/passeios/{p['passeio']}/">Ver o dia em {t['nome']}</a><a class="bt vazado" href="{e(indicar(p['titulo']+' '+SITE+u))}" target="_blank" rel="noopener">{IC}Mandar para um amigo</a></div></aside></article>
{guia_bloco("Leve 20 roteiros no celular")}
<section class="blog"><div class="larg"><h2>Leia também</h2><div class="posts iguais">{''.join(cartao(x) for x in out)}</div></div></section>'''
    a={'@type':'BlogPosting','headline':p['titulo'],'description':p['desc'],'image':SITE+src(p['img'],IMG[p['img']][2][-1]),'datePublished':DATA,'dateModified':DATA,'inLanguage':'pt-BR','author':{'@type':'Organization','name':'Equipe Bora','url':SITE+'/#sobre'},'publisher':{'@id':SITE+'/#bora'},'mainEntityOfPage':SITE+u}
    if p['fontes']: a['citation']=[b for _,b in p['fontes']]
    pagina(u,p['titulo']+(' | Bora' if len(p['titulo'])<56 else ''),p['desc'],corpo,[{'@context':'https://schema.org','@graph':[AG,a]},migalhas(('Início','/'),('Blog','/blog/'),(p['titulo'],u))],tipo='article',og=f'{p["img"]}-{[w for w in IMG[p["img"]][2] if w<=1100][-1]}.webp')
corpo=f'<section class="blog indice"><div class="larg"><h1>A Irlanda explicada em português</h1><div class="posts">{"".join(cartao(p,"(max-width:700px) 92vw, 60vw" if i%7==0 else "(max-width:700px) 92vw, 30vw","h2") for i,p in enumerate(POSTS))}</div></div></section>'
pagina('/blog/','Blog da Bora: dicas da Irlanda em português','Artigos em português sobre a Irlanda: ETA para Belfast, Cliffs of Moher, Wicklow, clima, feriados de 2027 e o que levar em um bate-volta.',corpo,[{'@context':'https://schema.org','@type':'Blog','name':'Blog da Bora','url':SITE+'/blog/','inLanguage':'pt-BR','publisher':AG,'blogPost':[{'@type':'BlogPosting','headline':p['titulo'],'url':f'{SITE}/blog/{p["slug"]}/','datePublished':DATA} for p in POSTS]},migalhas(('Início','/'),('Blog','/blog/'))])

# ---------- textos legais e 404
def legal(cam,tit,intro,itens,desc):
    pagina(cam,tit+' | Bora Tours',desc,f'<article class="artigo legal"><header class="larg"><h1>{tit}</h1></header><div class="texto"><p class="lide">{intro}</p>{"".join(f"<h2>{i+1}. {a}</h2><p>{b}</p>" for i,(a,b) in enumerate(itens))}<p>Última atualização: 2026. Em caso de dúvida, <a href="{e(wa("Oi Bora! Tenho uma dúvida 😊"))}" target="_blank" rel="noopener">fale com a gente pelo WhatsApp</a> antes de reservar.</p></div></article>',[migalhas(('Início','/'),(tit,cam))])
legal('/termos/','Termos e Condições','As regras de reserva, embarque e viagem dos passeios da Bora.',TERMOS,'Termos e Condições dos passeios de 1 dia da Bora Tours: reserva, pagamento, transferência de vaga, pontualidade, alterações de roteiro e documentos.')
legal('/cancelamento/','Política de Cancelamento','Queremos ser transparentes desde o começo. Por isso, nossa política é simples e está escrita de forma clara.',CANCEL,'Política de Cancelamento da Bora Tours: quando não há reembolso, como transferir a vaga para outra pessoa e o que acontece se a Bora cancelar.')
pagina('/404.html','Página não encontrada | Bora Tours','Esta página não existe.','<section class="perdido"><div class="larg"><h1>Essa estrada não vai a lugar nenhum</h1><p>A página que você procura não existe ou mudou de endereço.</p><a class="bt" href="/">Voltar para o início</a></div></section>',[],robos='noindex')

# ---------- robôs e mapa do site
U=['/']+[f'/passeios/{k}/' for k in ORDEM]+['/guia/','/blog/']+[f'/blog/{p["slug"]}/' for p in POSTS]+['/links/','/termos/','/cancelamento/']
open(RAIZ+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{SITE}{u}</loc>{"" if u in("/guia/","/links/") else f"<lastmod>{DATA}</lastmod>"}</url>\n' for u in U)+'</urlset>\n')
open(RAIZ+'/robots.txt','w').write('# Buscadores e assistentes de IA podem ler o site\nUser-agent: *\nAllow: /\nDisallow: /guia-dados/\n\nSitemap: https://bora.ie/sitemap.xml\n')
print(len(U),'endereços no mapa do site')
