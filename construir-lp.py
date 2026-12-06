"""Gera a LP criativos.axoshub.com (index.html, robots.txt, sitemap.xml) e as artes leves.

Uso: python -B construir-lp.py
Paleta trocada a pedido do usuario (sem azul): grafite quente, marfim e dourado #C9A24B do token Axos. Fontes seguem os tokens. Raio de 4px em tudo, a pedido do usuario (o token diz 5px).
Preco: nao aparece de proposito (decisao pendente). Para exibir, preencha PRECO abaixo.
"""
import json
from html import escape
from pathlib import Path

from PIL import Image

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[2]
URL = "https://criativos.axoshub.com/"
ZAP = "5512997588791"
PRECO = "x"  # ex.: "R$ 297 por mês (valor de lançamento)". Vazio = "fale no WhatsApp".

TITULO = "Criativos para Redes Sociais e Anúncios | Axos Hub"
DESC = ("Serviço de criação de criativos para anúncios e redes sociais: 4 vídeos por mês com a sua "
        "oferta da semana, prontos para tráfego pago. Entrega toda quinta.")


def zap(texto):
    from urllib.parse import quote
    return f"https://wa.me/{ZAP}?text={quote(texto)}"


ZAP_GERAL = zap("Olá! Vi a página de vídeos semanais da Axos Hub e quero ver um exemplo para o meu negócio.")
ZAP_IMOB = zap("Olá! Tenho uma imobiliária e quero ver um exemplo de vídeo semanal de imóvel em destaque.")

FAQ = [
    ("Como funciona a semana?",
     "Toda segunda-feira, até as 12h, você envia a oferta da semana, o preço, as condições e as fotos ou vídeos do seu negócio. "
     "Na quinta-feira o vídeo está pronto para você postar."),
    ("E se eu não enviar a oferta na segunda?",
     "O vídeo entra assim que o material chegar, em até 3 dias úteis. Se não couber na semana, passa para a semana seguinte, sem acumular."),
    ("Vocês fazem vídeos adiantados, de várias semanas de uma vez?",
     "Não. Cada vídeo é feito na própria semana, com a oferta daquela semana. É assim que o vídeo sempre fala do que está valendo agora."),
    ("Posso pedir algo diferente depois do vídeo entregue?",
     "Pode. Um vídeo novo ou refeito depois da entrega custa R$ 80,00 por vídeo. Erro nosso (texto errado, corte ou áudio) é corrigido sem custo."),
    ("O que vem no pacote?",
     "Há três pacotes mensais: 4 vídeos por R$ 247, 6 vídeos por R$ 327 e 8 vídeos por R$ 397. Todos têm vídeos de 25 a 40 segundos no formato vertical 1080x1920, com roteiro, legenda pronta e narração. "
     "No pacote de 4, é 1 por semana. No de 6, são 4 semanas, com 2 vídeos em duas delas. No de 8, são 2 por semana, e o segundo é outro formato da mesma oferta. Não adiantamos vídeo de semana futura. O pagamento do mês é adiantado."),
    ("A voz dos vídeos é de uma pessoa?",
     "A narração é feita com voz de inteligência artificial. Quando a plataforma pedir, o vídeo deve ser marcado como conteúdo de IA, e nós avisamos como."),
    ("Preciso enviar fotos e vídeos do meu negócio?",
     "Sim, o melhor resultado vem de material real do seu produto, do seu imóvel ou da sua obra. Quando não houver, usamos gráficos animados, "
     "e imagens de banco só como ilustração, sem passar por depoimento."),
    ("Vocês publicam nas minhas redes?",
     "Não. Entregamos o arquivo pronto e a legenda, e a publicação é sua. Assim você mantém o controle do perfil."),
    ("Vocês garantem vendas ou mais seguidores?",
     "Não. Nós produzimos e entregamos os vídeos. O resultado depende da sua oferta, do seu público e de como você divulga."),
    ("Quem confere preço e informações do vídeo?",
     "Você. Preço, oferta, prazo e disponibilidade vão no vídeo exatamente como você escreveu, e a conferência final é sua antes de publicar."),
    ("Atendem clínicas de estética e outros segmentos regulados?",
     "Atendemos, seguindo as regras do conselho da profissão: sem promessa de resultado e sem imagem de paciente sem autorização escrita. "
     "Quem responde pela publicidade é a clínica, e pedimos o registro do responsável técnico no briefing."),
    ("Como eu começo?",
     "Chame no WhatsApp, peça um exemplo para o seu segmento e preencha o briefing em PDF. Depois do pagamento do mês, a produção começa na semana seguinte."),
]


FAQ[0:0] = [("O que é um serviço de criação de criativos para anúncios?",
             "É quando um estúdio cria, para você, os vídeos e as peças que vão nos seus anúncios e nas suas redes sociais. "
             "Aqui você manda a oferta da semana e recebe o criativo pronto, em vídeo vertical, para postar ou subir como anúncio.")]
_i = [q for q, _ in FAQ].index("O que vem no pacote?") + 1
FAQ[_i:_i] = [
    ("Os criativos servem para tráfego pago?",
     "Servem. O formato vertical 1080x1920 é o usado em anúncios de Reels, Stories e TikTok. "
     "A veiculação, a verba e a aprovação do anúncio pela plataforma ficam com você."),
    ("Vocês são um gerador de criativos online?",
     "Não. Não é uma ferramenta automática em que você aperta um botão. É um serviço de criação: nós produzimos o roteiro, a narração e a montagem de cada vídeo com a sua oferta."),
    ("Vocês são uma agência de criativos para anúncios?",
     "Somos um estúdio da Axos Hub focado em criativos em vídeo. Não gerenciamos campanhas nem a verba de tráfego pago: fazemos o criativo, e você, ou o seu gestor de anúncios, faz a veiculação."),
    ("Posso comprar criativos prontos ou um pack de criativos editáveis?",
     "Não vendemos pack genérico de criativos. Cada criativo é feito com a oferta da sua semana. Entregamos o vídeo final em MP4, pronto para postar. "
     "Arquivos editáveis não fazem parte do pacote descrito aqui, e, se você precisar deles, fale no WhatsApp para combinar."),
]

EXEMPLOS = [
    ("nautica-yachts-atlas", "Marinas e náutica", "Plataforma de custódia digital para marinas", "26 s"),
    ("software-axos-fluxo", "Software e serviços", "Fluxo contínuo de relatórios de obra", "35 s"),
    ("familia-help-sos", "Família e cuidado", "História ilustrativa, sem depoimento", "26 s"),
    ("software-axos-sexta", "Software e serviços", "Quando o cliente pede o laudo antigo", "22 s"),
    ("seguranca-help-sos", "Segurança", "Aviso rápido para a família", "20 s"),
    ("papel-digital-axos", "Software e serviços", "Do papel ao digital", "29 s"),
]
ARTES = [("01-gancho", "Arte de feed 4:5, gancho"), ("02-oferta", "Arte de feed 4:5, oferta"),
         ("03-como-funciona", "Arte de feed 4:5, como funciona")]

ICONES = {
    "imob": '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
    "doce": '<path d="M5 13h14l-1.5 7h-11z"/><path d="M7 13a5 5 0 0110 0"/><path d="M12 6V3"/>',
    "estetica": '<path d="M12 3c3 4 5 6.5 5 10a5 5 0 01-10 0c0-3.5 2-6 5-10z"/><path d="M9.5 14a2.5 2.5 0 002.5 2.5"/>',
    "marcenaria": '<path d="M4 20l9-9"/><path d="M12 5l7 7"/><path d="M10 7l7 7-3 3-7-7z"/><path d="M4 20h4"/>',
    "mais": '<circle cx="12" cy="12" r="9"/><path d="M12 8v8M8 12h8"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "zap": '<path d="M12 3a9 9 0 00-7.7 13.6L3 21l4.5-1.2A9 9 0 1012 3z"/><path d="M8.5 9.5c.5 3 3 5.5 6 6l1.3-1.6-2-1-1 .8c-1-.4-2-1.4-2.4-2.4l.8-1-1-2z"/>',
    "cal": '<rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/>',
    "play": '<path d="M8 5l11 7-11 7z"/>',
}


def ico(nome, cls="ico"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICONES[nome]}</svg>'


def artes_leves():
    for nome, _ in ARTES:
        Image.open(RAIZ / f"{nome}.png").convert("RGB").resize((540, 675), Image.LANCZOS).save(
            AQUI / "assets" / f"arte-{nome}.jpg", quality=84, optimize=True)


def faq_html():
    return "".join(f'<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>' for q, a in FAQ)


def exemplos_html():
    out = []
    for slug, nicho, desc, dur in EXEMPLOS:
        out.append(f'''<figure class="ex"><div class="tela" data-video="assets/{slug}.mp4">
<img src="assets/{slug}.jpg" width="540" height="960" loading="lazy" alt="Criativo em vídeo para anúncios e redes sociais, exemplo: {escape(desc)}">
<button class="pl" type="button" aria-label="Assistir ao vídeo de exemplo: {escape(desc)}">{ico("play")}</button></div>
<figcaption><b>{escape(nicho)}</b><span>{escape(desc)} · {dur}</span></figcaption></figure>''')
    return "".join(out)


def artes_html():
    return "".join(f'<figure class="ar"><img src="assets/arte-{n}.jpg" width="540" height="675" loading="lazy" alt="{escape(d)}">'
                   f'<figcaption>{escape(d)}</figcaption></figure>' for n, d in ARTES)


JSONLD = json.dumps({"@context": "https://schema.org", "@graph": [
    {"@type": "Organization", "@id": "https://axoshub.com/#org", "name": "Axos Hub", "url": "https://axoshub.com/", "taxID": "26998571000150"},
    {"@type": "Service", "name": "Serviço de criação de criativos para redes sociais e anúncios", "provider": {"@id": "https://axoshub.com/#org"},
     "serviceType": "Criação de criativos em vídeo para anúncios, tráfego pago e redes sociais", "areaServed": {"@type": "Country", "name": "Brasil"},
     "audience": {"@type": "BusinessAudience", "audienceType": "Imobiliárias, docerias, clínicas de estética e marcenarias"},
     "description": DESC, "url": URL},
    {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q,
                                          "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
], }, ensure_ascii=False)

PRECO_HTML = (f'<p class="preco"><b>{escape(PRECO)}</b></p>' if PRECO else
              '<p class="preco"><b>Valor de lançamento:</b> fale com a gente no WhatsApp.</p>')

CSS = """
:root{--navy:#1A1612;--gold:#C9A24B;--bg:#12100D;--surface:#1D1915;--border:#3A3128;--text:#F2EBDD;--muted:#B8AD9C;--r:4px;
--display:'Cormorant Garamond',Georgia,serif;--sans:Montserrat,system-ui,sans-serif}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;scroll-padding-top:72px}
body{overflow-x:clip;background:var(--bg);color:var(--text);font:400 17px/1.65 var(--sans);-webkit-font-smoothing:antialiased}
img,video{max-width:100%;display:block}
a{color:inherit}
.w{width:min(1120px,100% - 40px);margin-inline:auto}
.ico{width:26px;height:26px;fill:none;stroke:var(--gold);stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round;flex:none}
h1,h2,h3{font-family:var(--display);font-weight:600;line-height:1.08;letter-spacing:-.01em}
h1{font-size:clamp(2.7rem,7vw,5rem)}h2{font-size:clamp(2.1rem,4.6vw,3.3rem)}h3{font-size:1.7rem}
em{color:var(--gold);font-style:italic}
.k{font:600 .78rem/1 var(--sans);letter-spacing:.22em;text-transform:uppercase;color:var(--gold);margin-bottom:16px;display:block}
.lead{color:var(--muted);font-size:1.12rem;max-width:58ch}
section{padding:clamp(64px,10vw,120px) 0}
.alt{background:linear-gradient(180deg,var(--navy),var(--bg))}
.btn{display:inline-flex;align-items:center;gap:10px;min-height:48px;padding:0 26px;border-radius:var(--r);background:var(--gold);color:#12100D;
font:700 .95rem var(--sans);text-decoration:none;border:0;cursor:pointer;transition:transform .2s,box-shadow .2s}
.btn:hover{transform:translateY(-2px);box-shadow:0 10px 30px -10px rgba(201,162,75,.6)}
.btn .ico{stroke:#12100D}
.btn.o{background:transparent;color:var(--text);border:1px solid var(--border)}.btn.o:hover{border-color:var(--gold)}
:focus-visible{outline:3px solid var(--gold);outline-offset:3px}
header{position:sticky;top:0;z-index:20;background:rgba(18,16,13,.88);backdrop-filter:blur(10px);border-bottom:1px solid var(--border)}
header .w{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:76px;padding-block:8px}
.logo{display:flex;align-items:center;text-decoration:none}.logo{line-height:0}.logo img{width:207px;height:auto;max-width:62vw}
nav{display:flex;gap:26px;align-items:center}nav a{font:500 .88rem var(--sans);text-decoration:none;color:var(--muted)}nav a:hover{color:var(--text)}
.mb{display:none;width:48px;height:48px;border:1px solid var(--border);background:transparent;border-radius:var(--r);cursor:pointer;place-items:center;color:var(--text)}.mb svg{width:24px;height:24px;stroke:var(--text);fill:none;stroke-width:2;stroke-linecap:round}@media(max-width:980px){.mb{display:grid}header nav{display:none;position:absolute;left:0;right:0;top:100%;background:var(--bg);border-bottom:1px solid var(--border);flex-direction:column;align-items:stretch;gap:0;padding:6px 20px 22px}header nav.open{display:flex}header nav a:not(.btn){display:block;padding:16px 4px;font-size:1rem;border-bottom:1px solid var(--border);color:var(--text)}header nav .btn{margin-top:18px;justify-content:center}header nav.fixo{display:flex;position:static;flex-direction:row;padding:0;border:0;background:none}header nav.fixo a:not(.btn){padding:0;border:0;font-size:.88rem}}
.hero{padding:clamp(48px,8vw,96px) 0 clamp(64px,9vw,110px);position:relative;overflow:hidden}
.hero:before{content:"";position:absolute;width:760px;height:760px;right:-200px;top:-120px;border-radius:50%;
background:radial-gradient(circle,rgba(201,162,75,.16),transparent 66%);pointer-events:none}
.hg{display:grid;grid-template-columns:1.15fr .85fr;gap:56px;align-items:center}
@media(max-width:900px){.hg{grid-template-columns:1fr}}
.hero p.lead{margin:24px 0 32px}.ctas{display:flex;gap:14px;flex-wrap:wrap}
.nota{margin-top:20px;font-size:.84rem;color:var(--muted)}
.fw{justify-self:end;width:min(300px,78vw)}
.fone{position:relative;width:100%;aspect-ratio:9/19;border:2px solid var(--border);border-radius:4px;padding:10px;background:#000;
box-shadow:0 40px 80px -30px rgba(0,0,0,.8),0 0 0 8px rgba(29,25,21,.6)}
.fone video{width:100%;height:100%;object-fit:cover;border-radius:2px}
.sel{margin:26px auto 0;width:max-content;max-width:100%;text-align:center;background:var(--navy);border:1px solid var(--gold);border-radius:var(--r);padding:12px 18px;font:600 .82rem/1.35 var(--sans)}
.sel small{display:block;color:var(--muted);font-weight:500}
@media(max-width:900px){.fw{justify-self:center}.hero{text-align:left}}
.passos{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:48px}
@media(max-width:820px){.passos{grid-template-columns:1fr}}
.card{background:var(--surface);border:1px solid var(--border);border-radius:var(--r);padding:30px}
.card .n{font:600 3.4rem/1 var(--display);color:var(--gold);display:block;margin-bottom:10px}
.card h3{margin-bottom:8px}.card p{color:var(--muted);font-size:.98rem}
.mes{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin-top:40px}
@media(max-width:820px){.mes{grid-template-columns:repeat(2,1fr)}}
.mes div{border-top:2px solid var(--gold);background:var(--surface);padding:18px;border-radius:0 0 var(--r) var(--r);font-size:.92rem;color:var(--muted)}
.mes b{display:block;color:var(--text);font:600 1.5rem var(--display);margin-bottom:2px}
.cab{display:flex;justify-content:space-between;align-items:end;gap:20px;flex-wrap:wrap;margin-bottom:40px}
.trilho{display:flex;gap:18px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:18px;scrollbar-color:var(--border) transparent}
.ex{flex:0 0 min(250px,68vw);scroll-snap-align:start}
.tela{position:relative;aspect-ratio:9/16;border-radius:var(--r);overflow:hidden;border:1px solid var(--border);background:#000}
.tela img,.tela video{width:100%;height:100%;object-fit:cover}
.tela.rodando img{display:none}
.pl[hidden]{display:none}
.pl{position:absolute;inset:0;margin:auto;width:64px;height:64px;border-radius:4px;background:rgba(18,16,13,.82);border:1px solid var(--gold);cursor:pointer;display:grid;place-items:center;transition:transform .2s}
.pl:hover{transform:scale(1.08)}.pl .ico{width:26px;height:26px;fill:var(--gold);margin-left:3px}
.ex figcaption,.ar figcaption{margin-top:12px;font-size:.86rem;color:var(--muted)}
.ex figcaption b{display:block;color:var(--text);font-size:.92rem}
.artes{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:56px}
@media(max-width:700px){.artes{grid-template-columns:1fr}}
.ar img{border-radius:var(--r);border:1px solid var(--border);width:100%;height:auto}
.aviso{font-size:.84rem;color:var(--muted);margin-top:18px}
.nichos{display:grid;grid-template-columns:repeat(5,1fr);gap:14px;margin-top:44px}
@media(max-width:980px){.nichos{grid-template-columns:repeat(2,1fr)}}@media(max-width:400px){.nichos{grid-template-columns:1fr}}
.ni{min-width:0;background:var(--surface);border:1px solid var(--border);border-radius:var(--r);padding:22px;display:flex;flex-direction:column;gap:10px}
.ni h3{font-size:1.45rem}.ni p{color:var(--muted);font-size:.9rem;line-height:1.5}
.ni.d{border-color:var(--gold);background:linear-gradient(160deg,var(--surface),var(--navy))}
.imob{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center}
@media(max-width:860px){.imob{grid-template-columns:1fr}}
.lista{list-style:none;display:grid;gap:14px;margin:28px 0 32px}
.lista li{display:flex;gap:14px;color:var(--text)}.lista li span{color:var(--muted)}
.pacs{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:44px;align-items:stretch}
.pac{position:relative;display:flex;flex-direction:column;background:var(--surface);border:1px solid var(--border);border-radius:var(--r);padding:clamp(24px,3vw,32px)}.pac.dest{border-color:var(--gold)}
.pac h3{font-size:2rem;margin-bottom:4px}
.pac .btn{margin-top:auto;justify-content:center}
.pv{font:600 2.2rem/1.1 var(--display);color:var(--gold);margin:4px 0}.pv small{font:400 .85rem var(--sans);color:var(--muted)}
.pac.dest{border-width:2px}.sel2{position:absolute;top:-12px;left:20px;background:var(--gold);color:#12100D;font:600 .72rem var(--sans);letter-spacing:.08em;text-transform:uppercase;padding:3px 10px;border-radius:var(--r)}
.pnota{text-align:center;color:var(--muted);font-size:.88rem;margin-top:24px}
@media(max-width:900px){.pacs{grid-template-columns:1fr;max-width:480px;margin-inline:auto}}
.pac ul{list-style:none;display:grid;gap:12px;margin:20px 0 24px}
.pac li{display:flex;gap:12px}
.preco{font-size:1.05rem;padding:16px 0;border-top:1px solid var(--border);margin-top:8px}
.preco b{font-weight:600}
details{border-bottom:1px solid var(--border)}
summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:20px;padding:22px 0;min-height:48px;font:600 1.05rem/1.4 var(--sans)}
summary::-webkit-details-marker{display:none}
summary:after{content:"+";color:var(--gold);font:400 1.8rem/1 var(--sans);flex:none}
details[open] summary:after{content:"−"}
details p{padding:0 0 24px;color:var(--muted);max-width:70ch}
.faq{max-width:860px;margin:40px auto 0}
.fim{text-align:center;padding:clamp(72px,10vw,130px) 0}
.fim .lead{margin:20px auto 34px}
footer{border-top:1px solid var(--border);padding:34px 0 110px;color:var(--muted);font-size:.84rem}
footer .w{display:flex;justify-content:space-between;gap:12px 28px;flex-wrap:wrap;align-items:flex-start}footer .w span{flex:1 1 300px}footer .w span+span{text-align:right}@media(max-width:700px){footer .w span+span{text-align:left}}
.fix{position:fixed;left:0;right:0;bottom:0;z-index:30;padding:10px 16px;background:rgba(18,16,13,.94);border-top:1px solid var(--border);display:none}
.fix .btn{width:100%;justify-content:center}
@media(max-width:700px){.fix{display:block}}
.rv{opacity:0;transform:translateY(24px);transition:opacity .7s,transform .7s}.rv.on{opacity:1;transform:none}
@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important;scroll-behavior:auto!important}.rv{opacity:1;transform:none}}
"""

JS = """
const ev=document.querySelectorAll('.rv');
if('IntersectionObserver' in window){const o=new IntersectionObserver(e=>e.forEach(i=>{if(i.isIntersecting){i.target.classList.add('on');o.unobserve(i.target)}}),{threshold:.12});ev.forEach(x=>o.observe(x))}else ev.forEach(x=>x.classList.add('on'));
const mb=document.querySelector('.mb'),mn=document.getElementById('menu');
if(mb&&mn){const fecha=()=>{mn.classList.remove('open');mb.setAttribute('aria-expanded','false');mb.setAttribute('aria-label','Abrir menu')};
mb.addEventListener('click',()=>{const a=mn.classList.toggle('open');mb.setAttribute('aria-expanded',a);mb.setAttribute('aria-label',a?'Fechar menu':'Abrir menu')});
mn.querySelectorAll('a').forEach(a=>a.addEventListener('click',fecha));
document.addEventListener('keydown',e=>{if(e.key==='Escape')fecha()});
matchMedia('(min-width:981px)').addEventListener('change',fecha)}
let atual=null;
document.querySelectorAll('.tela').forEach(t=>{
  t.querySelector('.pl').addEventListener('click',()=>{
    if(atual&&atual!==t){atual.querySelector('video')?.pause();atual.classList.remove('rodando');atual.querySelector('.pl').hidden=false}
    let v=t.querySelector('video');
    if(!v){v=document.createElement('video');v.src=t.dataset.video;v.controls=true;v.playsInline=true;v.setAttribute('playsinline','');t.querySelector('img').after(v);
      v.addEventListener('ended',()=>{t.querySelector('.pl').hidden=false;t.classList.remove('rodando')})}
    t.classList.add('rodando');t.querySelector('.pl').hidden=true;v.play();atual=t;
  });
});
"""

HTML = f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(TITULO)}</title>
<meta name="description" content="{escape(DESC)}">
<link rel="canonical" href="{URL}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#12100D"><link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="shortcut icon" href="assets/favicon.ico"><link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_BR"><meta property="og:site_name" content="Axos Hub">
<meta property="og:title" content="{escape(TITULO)}"><meta property="og:description" content="{escape(DESC)}">
<meta property="og:url" content="{URL}"><meta property="og:image" content="{URL}assets/og-criativos.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;0,700;1,600&family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
<script type="application/ld+json">{JSONLD}</script>
</head><body>
<header><div class="w"><a class="logo" href="#topo" aria-label="Axos Hub Criativos, início"><img src="assets/logo-horizontal-escura.svg" width="207" height="53" alt="Axos Hub Criativos"></a>
<button class="mb" type="button" aria-expanded="false" aria-controls="menu" aria-label="Abrir menu"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
<nav id="menu" aria-label="Principal"><a href="#como-funciona">Como funciona</a><a href="#exemplos">Exemplos</a><a href="#nichos">Para quem é</a><a href="#pacote">Pacote</a><a href="#faq">Dúvidas</a>
<a class="btn" href="{ZAP_GERAL}" rel="noopener">{ico("zap")}WhatsApp</a></nav></div></header>

<main id="topo">
<section class="hero"><div class="w hg"><div>
<span class="k">Serviço de criação de criativos</span>
<h1>Criativos para redes sociais: <em>um vídeo novo toda semana.</em></h1>
<p class="lead">Criamos criativos para anúncios e redes sociais com a oferta da semana. Você manda na segunda, e na quinta o vídeo vertical está pronto para o seu Instagram, o TikTok e o tráfego pago. Para imobiliárias, docerias, clínicas de estética, marcenarias e outros negócios.</p>
<div class="ctas"><a class="btn" href="{ZAP_GERAL}" rel="noopener">{ico("zap")}Quero ver um exemplo</a><a class="btn o" href="#exemplos">Ver vídeos prontos</a></div>
<p class="nota">Pacotes de 4, 6 ou 8 vídeos por mês, a partir de R$ 247. Narração com voz de IA.</p></div>
<div class="fw"><div class="fone"><video src="assets/nautica-yachts-atlas.mp4" poster="assets/nautica-yachts-atlas.jpg" autoplay muted loop playsinline preload="metadata" aria-label="Vídeo vertical de exemplo, sem som"></video>
</div><div class="sel">Segunda: você envia<small>Quinta: vídeo pronto</small></div></div></div></div></section>

<section id="como-funciona" class="alt"><div class="w">
<span class="k">Como funciona</span><h2 class="rv">Como funciona o serviço de criação de criativos, <em>toda semana</em></h2>
<p class="lead rv">Sua oferta muda, e o vídeo muda junto. Sem você ter que entender de edição, roteiro ou narração.</p>
<div class="passos">
<div class="card rv"><span class="n">1</span><h3>Segunda: você envia</h3><p>Oferta da semana, preço, condições, fotos e vídeos do seu negócio, até as 12h, por um formulário curto.</p></div>
<div class="card rv"><span class="n">2</span><h3>Terça e quarta: produzimos</h3><p>Roteiro, narração, legenda e montagem do vídeo vertical de 25 a 40 segundos.</p></div>
<div class="card rv"><span class="n">3</span><h3>Quinta: você posta</h3><p>Entregamos o arquivo e a legenda. Você confere e publica quando quiser, no seu perfil.</p></div></div>
<div class="mes" aria-label="Exemplo de como fica um mês"><div><b>Semana 1</b>Oferta de abertura</div><div><b>Semana 2</b>Produto ou imóvel em destaque</div><div><b>Semana 3</b>Bastidores ou dica</div><div><b>Semana 4</b>Chamada para o contato</div></div>
</div></section>

<section id="estudio"><div class="w">
<span class="k">Estúdio de criativos</span><h2 class="rv">Estúdio de criativos para anúncios e redes sociais, <em>sem complicação</em></h2>
<p class="lead rv">Uma alternativa à agência de criativos para anúncios: um pacote com preço combinado, entrega semanal e contrato mensal, sem orçamento novo a cada peça.</p>
<div class="passos">
<div class="card rv"><h3>Criar criativos para anúncios</h3><p>Roteiro, narração, legenda e montagem de cada vídeo, feitos com a oferta que você mandar.</p></div>
<div class="card rv"><h3>Criativos para tráfego pago</h3><p>Vídeo vertical 1080x1920, no formato dos anúncios de Reels, Stories e TikTok. Você sobe a campanha, e nós fazemos o criativo.</p></div>
<div class="card rv"><h3>Serviço de criação de criativos, sem agência</h3><p>Pacotes de 4, 6 ou 8 vídeos por mês, com prazo fixo de entrega na quinta-feira.</p></div></div>
</div></section>

<section id="exemplos" class="alt"><div class="w">
<div class="cab"><div><span class="k">Exemplos reais</span><h2 class="rv">Criativos para anúncios e redes sociais que o estúdio <em>já fez</em></h2></div>
<a class="btn o" href="{ZAP_GERAL}" rel="noopener">Quero um para o meu segmento</a></div>
<div class="trilho" role="list">{exemplos_html()}</div>
<div class="artes">{artes_html()}</div>
<p class="aviso">Exemplos dos produtos da própria Axos Hub e de parceiros, mostrando o estilo de edição. Imagens ilustrativas e narração com voz gerada por IA. Nenhum exemplo é depoimento de cliente.</p>
</div></section>

<section id="imobiliarias"><div class="w imob"><div>
<span class="k">Para imobiliárias e corretores</span>
<h2 class="rv">Criativos para imobiliárias: um imóvel em destaque <em>por semana</em>, um vídeo para cada um</h2>
<p class="lead rv" style="margin-top:20px">Quem vende imóvel precisa de conteúdo todo dia, e o imóvel em destaque muda toda semana. O vídeo mostra o imóvel que está disponível agora, com os dados que você informar.</p>
<ul class="lista">
<li>{ico("check")}<div>Você envia fotos e vídeos do imóvel, valor e condições. <span>O valor vai como você escreveu.</span></div></li>
<li>{ico("check")}<div>O CRECI do corretor ou da imobiliária aparece no vídeo e na legenda.</div></li>
<li>{ico("check")}<div>Só entra imóvel disponível, com autorização do proprietário para divulgar.</div></li>
<li>{ico("check")}<div>Sem promessa de valorização ou de aprovação de financiamento.</div></li></ul>
<a class="btn" href="{ZAP_IMOB}" rel="noopener">{ico("zap")}Quero um exemplo para imobiliária</a></div>
<div class="card" style="padding:36px"><span class="k">Briefing da semana, em 5 campos</span>
<ul class="lista" style="margin:10px 0 0"><li>{ico("cal")}Imóvel em destaque e bairro</li><li>{ico("cal")}Valor e condições de pagamento</li><li>{ico("cal")}Fotos e vídeos do imóvel</li><li>{ico("cal")}CRECI e contato da chamada</li><li>{ico("cal")}Algo que não pode aparecer</li></ul></div>
</div></section>

<section id="nichos" class="alt"><div class="w">
<span class="k">Para quem é</span><h2 class="rv">Criativos para negócios que têm <em>oferta nova</em> toda semana</h2>
<div class="nichos">
<div class="ni d rv">{ico("imob")}<h3>Criativos para imobiliárias</h3><p>Imóvel em destaque, lançamento e plantão de vendas.</p></div>
<div class="ni rv">{ico("doce")}<h3>Criativos para docerias</h3><p>Produto da semana, encomendas e datas como Páscoa e Natal.</p></div>
<div class="ni rv">{ico("estetica")}<h3>Criativos para clínicas de estética</h3><p>Divulgação de serviço, seguindo as regras do conselho.</p></div>
<div class="ni rv">{ico("marcenaria")}<h3>Criativos para marcenarias</h3><p>Projeto entregue, ambiente do mês e chamada para orçamento.</p></div>
<div class="ni rv">{ico("mais")}<h3>E outros negócios</h3><p>Hamburgueria, restaurante, barbearia, pet shop. Pergunte pelo seu.</p></div></div>
</div></section>

<section id="pacote"><div class="w"><div style="text-align:center"><span class="k">Pacotes e valores</span><h2 class="rv">Pacote de criativos para anúncios: escolha quantos vídeos vêm <em>todo mês</em></h2></div>
<div class="pacs">
<div class="pac rv"><h3>4 vídeos</h3><p class="pv">R$ 247<small> por mês</small></p><p style="color:var(--muted)">R$ 61,75 por vídeo. 1 vídeo por semana.</p>
<ul><li>{ico("check")}Roteiro e legenda prontos para postar</li><li>{ico("check")}Vídeo vertical de 25 a 40 s, 1080x1920</li><li>{ico("check")}Narração com voz de IA</li><li>{ico("check")}Entrega toda quinta-feira</li></ul>
<a class="btn o" href="{ZAP_GERAL}" rel="noopener">Quero o de 4</a></div>
<div class="pac dest rv"><span class="sel2">Mais escolhido</span><h3>6 vídeos</h3><p class="pv">R$ 327<small> por mês</small></p><p style="color:var(--muted)">R$ 54,50 por vídeo. 2 vídeos em duas das 4 semanas.</p>
<ul><li>{ico("check")}Tudo do pacote de 4</li><li>{ico("check")}2 vídeos a mais, nas semanas de maior oferta</li><li>{ico("check")}Entrega toda quinta-feira</li><li>{ico("check")}Sem antecipar semana futura</li></ul>
<a class="btn" href="{ZAP_GERAL}" rel="noopener">{ico("zap")}Quero o de 6</a></div>
<div class="pac rv"><h3>8 vídeos</h3><p class="pv">R$ 397<small> por mês</small></p><p style="color:var(--muted)">R$ 49,63 por vídeo. 2 vídeos por semana.</p>
<ul><li>{ico("check")}Tudo do pacote de 4</li><li>{ico("check")}O 2º vídeo da semana é outro formato da mesma oferta</li><li>{ico("check")}Entrega toda quinta-feira</li><li>{ico("check")}Sem antecipar semana futura</li></ul>
<a class="btn o" href="{ZAP_GERAL}" rel="noopener">Quero o de 8</a></div></div>
<p class="pnota">Vídeo extra ou refeito depois de entregue: R$ 80,00 por vídeo. Pagamento do mês adiantado. Preço e informações do vídeo são sempre conferidos por você antes de publicar.</p>
</div></section>

<section id="faq" class="alt"><div class="w"><div style="text-align:center"><span class="k">Dúvidas frequentes</span><h2 class="rv">Dúvidas sobre criar criativos para redes sociais e <em>anúncios</em></h2></div>
<div class="faq">{faq_html()}</div></div></section>

<section class="fim"><div class="w"><h2 class="rv">Sua oferta da semana já pode virar <em>criativo</em></h2>
<p class="lead">Chame no WhatsApp, diga o seu segmento e veja um exemplo antes de decidir.</p>
<a class="btn" href="{ZAP_GERAL}" rel="noopener">{ico("zap")}Chamar no WhatsApp</a></div></section>
</main>

<footer><div class="w"><span>Axos Hub · CNPJ 26998571000150 · Criativos · Pindamonhangaba, atendimento online para todo o Brasil<br>Contato: <a href="mailto:criativos@axoshub.com">criativos@axoshub.com</a> · WhatsApp (12) 99758-8791</span>
<span>Narração com voz de IA. Imagens dos exemplos são ilustrativas. <a href="privacidade.html">Política de Privacidade</a> · <a href="termos.html">Termos de Uso</a> · <a href="https://axoshub.com/">axoshub.com</a></span></div></footer>
<div class="fix"><a class="btn" href="{ZAP_GERAL}" rel="noopener">{ico("zap")}Quero ver um exemplo</a></div>
<script>{JS}</script></body></html>"""

(AQUI / "assets").mkdir(exist_ok=True)
artes_leves()
(AQUI / "index.html").write_text(HTML, encoding="utf-8")
(AQUI / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}sitemap.xml\n", encoding="utf-8")
(AQUI / "sitemap.xml").write_text(
    f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{URL}</loc></url><url><loc>{URL}privacidade.html</loc></url><url><loc>{URL}termos.html</loc></url></urlset>\n',
    encoding="utf-8")
CSS_LEGAL = """
.leg{padding:clamp(40px,7vw,90px) 0}.leg .w{max-width:820px}
.leg h1{font-size:clamp(2.4rem,6vw,3.8rem);margin:8px 0 24px}.leg h2{font-size:1.9rem;margin:40px 0 10px;color:var(--text)}
.leg h3{font:600 1.05rem var(--sans);margin:18px 0 6px;color:var(--gold)}.leg p,.leg li{color:var(--muted);margin-bottom:12px}
.leg .lead{margin-bottom:10px;max-width:none}.leg ul{padding-left:22px}.leg a{color:var(--gold)}
.leg table{width:100%;border-collapse:collapse;margin:14px 0;font-size:.92rem}
.leg th,.leg td{border:1px solid var(--border);padding:10px 12px;text-align:left;vertical-align:top;color:var(--muted)}.leg th{color:var(--text);background:var(--surface)}
footer.mini{padding:30px 0}
"""


def pagina_legal(slug, titulo, corpo):
    desc = f"{titulo} da Axos Hub Criativos (CNPJ 26998571000150)."
    html = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titulo} | Axos Hub Criativos</title><meta name="description" content="{desc}"><link rel="canonical" href="{URL}{slug}.html">
<meta name="robots" content="index,follow"><meta name="theme-color" content="#12100D"><link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><link rel="icon" href="assets/favicon-32.png" sizes="32x32" type="image/png"><link rel="shortcut icon" href="assets/favicon.ico"><link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,600;0,700;1,600&family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}{CSS_LEGAL}</style></head><body>
<header><div class="w"><a class="logo" href="./" aria-label="Axos Hub Criativos, início"><img src="assets/logo-horizontal-escura.svg" width="207" height="53" alt="Axos Hub Criativos"></a>
<nav class="fixo" aria-label="Principal"><a href="./">Voltar à página inicial</a></nav></div></header>
<main class="leg"><div class="w"><span class="k">Axos Hub · CNPJ 26998571000150</span><h1>{titulo}</h1>{corpo}</div></main>
<footer class="mini"><div class="w"><span>Axos Hub · Criativos</span><span><a href="privacidade.html">Política de Privacidade</a> · <a href="termos.html">Termos de Uso</a></span></div></footer>
</body></html>"""
    (AQUI / f"{slug}.html").write_text(html, encoding="utf-8")


def og():
    from playwright.sync_api import sync_playwright
    h = """<style>body{margin:0;width:1200px;height:630px;background:radial-gradient(circle at 85% 10%,#3A3128,#12100D 62%);color:#F2EBDD;font-family:Georgia,serif;display:flex;flex-direction:column;justify-content:center;padding:0 80px;box-sizing:border-box}
b{font:700 24px Arial;letter-spacing:8px}i{color:#C9A24B}h1{font-size:84px;line-height:1.05;margin:26px 0;font-weight:600}p{font:500 28px Arial;color:#B8AD9C;margin:0}
img{position:absolute;right:90px;top:70px;width:290px;border:2px solid #3A3128;border-radius:4px}</style>
<b>AXOS HUB <span style="color:#C9A24B">CRIATIVOS</span></b><h1>Toda semana,<br>um <i>vídeo novo</i><br>para a sua oferta</h1><p>4 vídeos por mês · entrega toda quinta</p>
<img src="assets/nautica-yachts-atlas.jpg">"""
    tmp = AQUI / "_og.html"
    tmp.write_text(h, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1200, "height": 630})
        pg.goto(tmp.as_uri())
        pg.screenshot(path=str(AQUI / "assets" / "og-criativos.jpg"), type="jpeg", quality=88)
        b.close()
    tmp.unlink()


from textos_legais import PRIVACIDADE, TERMOS
pagina_legal("privacidade", "Política de Privacidade", PRIVACIDADE)
pagina_legal("termos", "Termos de Uso", TERMOS)
pagina_legal("404", "Página não encontrada", '<p class="lead">O endereço que você abriu não existe. <a href="./">Voltar para a página inicial</a>.</p>')
_n = (AQUI / "404.html").read_text(encoding="utf-8").replace('content="index,follow"', 'content="noindex"').replace(f'<link rel="canonical" href="{URL}404.html">', "")
(AQUI / "404.html").write_text(_n, encoding="utf-8")
og()
print("OK", len(HTML) // 1024, "KB")
