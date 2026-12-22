# -*- coding: utf-8 -*-
"""Camada premium da página principal (visual + seções novas). Usada por build.py.
Depoimentos de ALUNOS SEUS: salve os prints em depoimentos/ (jpg, png ou webp) e rode build.py."""
import os, glob
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
# >>> Link de pagamento do plano de R$10. Enquanto vazio, o botão abre o WhatsApp.
CHECKOUT_10 = ""

CSS = r"""
<style>
:root{--o:#FF7A1A;--o2:#e56300;--gold:#F6C453;--green:#12C43A;--navy:#06102A;--navy2:#0B1B45;--blue:#2F7BFF}
body.premium h2{font-size:clamp(25px,6vw,38px)}
body.premium h2:after{content:"";display:block;width:74px;height:4px;border-radius:9px;margin:14px auto 0;background:linear-gradient(90deg,var(--gold),var(--o))}
body.premium section{position:relative}
body.premium .dark{background:radial-gradient(900px 420px at 50% -10%,#163271 0,transparent 70%),var(--navy)}
body.premium .dark2{background:var(--navy2)}
body.premium .light{background:linear-gradient(180deg,#fff,#F3F6FD)}
body.premium .dark .card,body.premium details{background:linear-gradient(160deg,#12265a,#0b1838);border-color:#27407d}
body.premium .dark .card{box-shadow:0 10px 30px #0005;border-top:3px solid var(--gold)}
body.premium .light .blk{background:#fff;box-shadow:0 10px 30px #0b1b4514;border-left:4px solid var(--o)}
body.premium .how div{background:#fff;box-shadow:0 8px 24px #0b1b4514}
body.premium .btn:not(.black):not(.ghost){background:linear-gradient(180deg,#1FDB4A,#0A9E2C);box-shadow:0 12px 34px #12c43a66,inset 0 1px 0 #fff6}
body.premium .tag{background:linear-gradient(90deg,#FFE39A,var(--gold));border:0;color:#2a1c00}
body.premium .video{border-color:var(--gold);box-shadow:0 24px 60px #000a,0 0 0 6px #f6c45322}
body.premium h1 .o,body.premium .dark h2 .o{color:var(--gold)}
body.premium .num{background:linear-gradient(150deg,var(--gold),var(--o));color:#1d1200}
body.premium .about img{border-color:var(--gold);box-shadow:0 18px 40px #0b1b4540}
body.premium footer{background:#040a1c}
body.premium .final{background:linear-gradient(135deg,#FF8A1F,#E85D00)}
.lead{text-align:center;max-width:560px;margin:-6px auto 28px}
/* faixa de destaques */
.strip{background:#FF6B00;color:#fff;padding:16px 0!important}
.strip div.wrap{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.strip span{display:flex;align-items:center;justify-content:center;gap:8px;font-weight:700;font-size:14px;line-height:1.25}
.strip .ic{width:22px;height:22px;flex:none}
/* caminho do cliente */
.flow{display:grid;gap:30px;margin-top:30px}
.fl{position:relative;background:#fff;border-radius:18px;padding:20px 14px;text-align:center;box-shadow:0 10px 30px #0b1b4517;border-top:4px solid var(--c)}
.fl i{display:flex;width:58px;height:58px;margin:0 auto 10px;border-radius:16px;align-items:center;justify-content:center;background:var(--c);color:#fff}
.fl .ic{width:30px;height:30px}
.fl b{display:block;font-family:Montserrat,sans-serif;text-transform:uppercase;font-size:14px}
.fl small{display:block;font-size:14px;color:#555;line-height:1.4;margin-top:4px}
.fl:not(:last-child):after{content:"↓";position:absolute;left:0;right:0;bottom:-30px;font-size:22px;font-weight:700;color:var(--o)}
/* antes x depois */
.vs{display:grid;gap:16px;margin-top:30px;text-align:left}
.vs>div{border-radius:18px;padding:20px;background:#fff;box-shadow:0 10px 30px #0b1b4514;border-top:5px solid #E5484D}
.vs>div+div{border-top-color:var(--green)}
.vs h3{margin-bottom:8px;color:var(--navy)}
.vs ul{list-style:none}.vs li{padding:8px 0 8px 30px;position:relative;font-size:15px;color:#333;border-bottom:1px solid #eef0f6}
.vs li:before{content:"✕";position:absolute;left:4px;color:#E5484D;font-weight:800}
.vs>div+div li:before{content:"✓";color:#0A9E2C}
/* bônus */
.bonus{max-width:600px;margin:0 auto;background:#fff;border-radius:20px;padding:4px 14px;box-shadow:0 20px 45px #0007;border:2px solid var(--gold)}
.bn{display:flex;gap:14px;align-items:center;padding:14px 0;border-bottom:1px solid #e8ebf3}
.bn:last-child{border-bottom:0}
.bn .art{flex:none;width:52px;height:52px;border-radius:50%;background:#E11D1D;color:#fff;display:flex;align-items:center;justify-content:center;font-size:28px;font-weight:700;line-height:1}
.bn h3{font-size:14px;line-height:1.25;color:var(--navy)}
.bonus .bn h3 em{font-style:normal;color:#E11D1D;display:block;font-size:11px;letter-spacing:.1em}
.dark .bn p{color:#555;font-size:13.5px;line-height:1.35;margin-top:3px}
/* alunos */
.alunos{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));margin-bottom:24px}
.alunos img{width:100%;border-radius:14px;border:3px solid var(--o);box-shadow:0 10px 30px #0b1b4522}
.conta{background:var(--navy);color:#fff;border-radius:24px;padding:28px 20px;text-align:center;border:2px solid var(--gold);box-shadow:0 20px 50px #0b1b4540}
.light .conta p{color:#d9e0f5}
.conta .stars{color:var(--gold);font-size:30px;letter-spacing:6px}
.conta h3{font-size:20px;margin:8px 0 10px}
body.premium .conta .how div{background:#12265a;color:#fff;box-shadow:none}
/* ofertas */
.offers{display:grid;gap:34px;max-width:520px;margin:0 auto}
.of{text-align:center;min-width:0}
.of .lbl{display:inline-block;font-family:Montserrat,sans-serif;font-weight:800;text-transform:uppercase;font-size:clamp(11px,3.2vw,15px);border-radius:99px;padding:7px 12px;margin-bottom:12px;background:#fff;color:var(--navy);white-space:nowrap}
.of.best .lbl{background:linear-gradient(90deg,#FFE39A,var(--gold));color:#2a1c00}
.of .art{display:block;border-radius:14px;overflow:hidden;border:2px solid #ffffff44;box-shadow:0 18px 40px #000a}
.of.best .art{border-color:var(--gold);box-shadow:0 0 0 4px #f6c45333,0 18px 40px #000a}
.of .art{background:#fff;text-decoration:none}
.of img{width:100%;height:auto}
.of ul{list-style:none;text-align:left;padding:4px 14px 10px}
.of li{display:flex;gap:11px;align-items:flex-start;padding:12px 0;border-bottom:1px solid #e3e7f0;color:#06102A;font-size:19px;font-weight:600;line-height:1.35}
.of li:last-child{border-bottom:0}
.of li u{text-decoration:underline;text-decoration-color:#E11D1D;text-decoration-thickness:4px;text-underline-offset:5px;text-decoration-skip-ink:none}
.of li:before{content:"✓";flex:none;width:26px;height:26px;border-radius:50%;background:#0A9E2C;color:#fff;font-size:16px;font-weight:800;display:flex;align-items:center;justify-content:center}
.of li b{font-weight:800;color:#0B3FA8}
.of .btn{margin-top:14px;font-size:clamp(13px,3.6vw,18px);padding:16px 6px}
/* início com as cores originais */
body.premium .hero{background:#0A0A0A}
body.premium .hero .tag{background:none;border:1px solid var(--o);color:var(--o)}
body.premium .hero h1 .o{color:#FF6B00}
body.premium .hero .video{border-color:#FF6B00;box-shadow:none}
body.premium .hero .btn:not(.black):not(.ghost){background:#FF6B00;box-shadow:0 10px 30px rgba(255,107,0,.35)}
body.premium .final .cursotag{color:#0A0A0A!important}
/* sobre */
body.premium .about img{width:280px;height:350px}
@media(min-width:700px){
.strip div.wrap{grid-template-columns:repeat(4,1fr)}
.flow{grid-template-columns:repeat(4,1fr);gap:28px}
.fl:not(:last-child):after{content:"→";left:auto;right:-24px;bottom:40%}
.vs{grid-template-columns:1fr 1fr}
}
</style>
"""


def build(body, ic, cfg):
    for n, d in (
        ("book", '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>'),
        ("search", '<circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.6" y2="16.6"/>'),
        ("money", '<line x1="12" y1="1" x2="12" y2="23"/><path d="M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/>'),
        ("send", '<line x1="22" y1="2" x2="11" y2="13"/><polygon points="22 2 15 22 11 13 2 9 22 2"/>'),
    ):
        ic.__globals__["ICONS"][n] = d

    def sec(cls, inner, wide=False, idd=""):
        return '<section class="%s"%s><div class="wrap%s">%s</div></section>\n' % (
            cls, ' id="%s"' % idd if idd else "", " wide" if wide else "", inner)

    strip = sec("strip", "".join("<span>%s%s</span>" % (ic(i), t) for i, t in (
        ("play", "Videoaulas passo a passo"), ("phone", "Assista pelo celular"),
        ("bolt", "Acesso imediato"), ("shield", "Garantia de 7 dias"))), True)

    flow = ('<p class="how2">O caminho do cliente, desenhado</p><div class="flow">' + "".join(
        '<div class="fl rv" style="--c:%s"><i>%s</i><b>%s</b><small>%s</small></div>' % (c, ic(i), t, d) for c, i, t, d in (
            ("#2F7BFF", "send", "1. Você anuncia", "Seu serviço aparece no Instagram e no Facebook"),
            ("#C13584", "user", "2. A pessoa vê", "Gente da região que você escolheu"),
            ("#12A84A", "msg", "3. Chama no Whats", "Quem se interessa manda mensagem"),
            ("#FF7A1A", "money", "4. Você orça", "Apresenta o preço e negocia o serviço"))) + '</div>')

    vs = ('<div class="vs rv"><div><h3>Sem um método</h3><ul><li>Espera a indicação aparecer</li>'
          '<li>Impulsiona no escuro</li><li>Não sabe para quem o anúncio aparece</li><li>Gasta sem saber o que olhar</li></ul></div>'
          '<div><h3>Com o passo a passo</h3><ul><li>Você mesmo cria o anúncio</li><li>Escolhe a região e o valor por dia</li>'
          '<li>Leva a pessoa direto para o WhatsApp</li><li>Sabe o que acompanhar e ajustar</li></ul></div></div>')

    bonus = (
        ("#FF7A1A", "Livro Atraia Mais Clientes sem Investir Nada", "Divulgue seu serviço sem pagar anúncio."),
        ("#2F7BFF", "Orçamento Profissional", "Apresente seu preço com clareza e confiança."),
        ("#7A3FF2", "Como Encontrar Serviços Pequenos e Lucrativos", "Trabalhos rápidos para os dias parados."),
        ("#128C7E", "Como Automatizar o Atendimento no WhatsApp + Vídeos de Obras Prontos que Viralizam", "Responda mais rápido e tenha o que postar."),
        ("#D9327A", "Fazendo a IA Fazer Tudo Para Você", "A Inteligência Artificial ajudando na divulgação."),
    )
    bonus_html = sec("dark", '<h2>+ 5 <span style="color:#FF2D2D">super bônus</span></h2><div class="bonus">' + "".join(
        '<div class="bn" style="--c:%s"><div class="art" aria-hidden="true">➜</div><div><h3><em>BÔNUS %d</em>%s</h3><p>%s</p></div></div>'
        % (c, n, t, d) for n, (c, t, d) in enumerate(bonus, 1)) + '</div>'
        '<p class="note">Bônus do Plano Completo.</p><a class="btn" href="#oferta">QUERO O CURSO + BÔNUS</a>', False, "bonus")

    prints = sorted(p for e in ("jpg", "jpeg", "png", "webp") for p in glob.glob(os.path.join(HERE, "depoimentos", "*." + e)))
    gal = ('<div class="alunos">' + "".join('<img loading="lazy" src="depoimentos/%s" alt="Avaliação de aluno">'
           % quote(os.path.basename(p)) for p in prints) + '</div>') if prints else ""
    zap = "https://wa.me/%s?text=%s" % (cfg["WHATS"], quote("Olá! Fiz o curso, apliquei e quero contar como foi: "))
    alunos = sec("light", '<h2>Já comprou o curso <span class="o">e aplicou?</span></h2>' + gal +
        '<div class="conta rv"><div class="stars">★★★★★</div><h3>Conte o que aconteceu</h3>'
        '<p>Sua experiência ajuda outro profissional a decidir. Pode ser simples, do seu jeito.</p><div class="how">'
        '<div><span class="n">1</span><span>O que você aplicou do curso</span></div>'
        '<div><span class="n">2</span><span>O que mudou (mensagens, orçamentos, serviços)</span></div>'
        '<div><span class="n">3</span><span>Se quiser, mande um print</span></div></div>'
        '<a class="btn" target="_blank" rel="noopener" href="%s">ENVIAR MEU DEPOIMENTO</a>'
        '<p class="sub">Só publicamos com a sua autorização.</p></div>' % zap, True)

    link10 = CHECKOUT_10 or "https://wa.me/%s?text=%s" % (cfg["WHATS"], quote("Olá! Quero comprar o plano de R$ 10"))
    l10 = ["<b>Curso:</b> Aprenda a criar seu próprio anúncio para atrair mais clientes",
           "<b>Bônus:</b> <u>Seu Primeiro Cliente Sem Investir Nada</u>", "<b>Bônus:</b> Apareça no Google",
           "<b>Bônus:</b> <u>Como Encontrar Serviços Rápidos e Lucrativos</u>",
           "<b>Bônus:</b> Orçamento Profissional com Inteligência Artificial (completo)"]
    l37 = ["<b>Curso</b> em videoaulas", "<b>PDF:</b> Como Atrair Mais Clientes com Tráfego Pago nas Redes Sociais",
           "<u><b>Site profissional</b></u> para o seu negócio, de um jeito fácil e simples com IA",
           "<b>Google Meu Negócio</b> para aparecer no Google", "<b>Técnicas de vendas</b> no WhatsApp",
           "<b>Curso:</b> Como Atrair Mais Clientes no Facebook e Instagram sem Investir"] + l10[1:] + ["<b>Certificado</b> de Conclusão"]
    offers = "".join(
        '<div class="of %s rv"><span class="lbl">%s</span><a class="art" data-checkout href="%s" rel="noopener">'
        '<img loading="lazy" src="img/%s" width="1024" height="%d" alt="%s"><ul>%s</ul></a>'
        '<a class="btn" data-checkout href="%s" rel="noopener">%s</a></div>'
        % (cls, lbl, href, img, h, alt, "".join("<li><span>%s</span></li>" % i for i in items), href, label)
        for cls, lbl, href, img, h, alt, items, label in (
            ("", "Opção de R$ 10", link10, "topo-10.jpg", 450,
             "Aprenda a atrair mais clientes: de R$ 197 por R$ 10, pagamento único", l10, "QUERO POR R$ 10"),
            ("best", "★ Opção de R$ 37", cfg["CHECKOUT"], "topo-37.jpg", 556,
             "Curso que te ensina a conseguir clientes na internet: de R$ 197 por R$ 37, pagamento único", l37, "QUERO POR R$ 37")))
    offer_sec = sec("dark", '<h2>Escolha a sua <span class="o">oferta</span></h2><p class="lead">Pagamento único. Toque na oferta que você quer.</p>'
        '<div class="offers">' + offers + '</div>'
        '<div class="seals"><span class="seal">%sCompra segura</span><span class="seal">%sAcesso imediato</span><span class="seal">%sGarantia de 7 dias</span></div>'
        '<p class="warn">O valor investido em anúncio é pago direto ao Facebook/Instagram e não está incluso no preço do curso.</p>'
        % (ic("lock"), ic("bolt"), ic("shield")), True, "oferta")

    def swap(s, old, new):
        assert s.count(old) >= 1, "trecho não encontrado: " + old[:60]
        return s.replace(old, new, 1)


    # seção sobre (texto e foto novos)
    a = body.index('<h2>Quem <span class="o">sou eu</span></h2>')
    b = body.index('<div class="badge">', a)
    body = (body[:a] + '<h2>Sobre <span class="o">o Lucas</span></h2>\n<div class="about rv">\n'
            '<img loading="lazy" src="lucas.jpg" alt="Lucas segurando peças de gesso" width="280" height="350">\n<div>\n'
            '<p>Em 2025, eu estava sem direção, procurando uma atividade que realmente valesse a pena. Foi quando conheci o gesso 3D e enxerguei uma boa oportunidade: os materiais tinham um preço acessível, então dava para começar com baixo custo.</p>'
            '<p>Minha dúvida era outra: como conseguir clientes, se eu estava apenas começando? Como eu já tinha conhecimento em marketing digital e vendas pela internet, resolvi aplicar isso no meu novo negócio.</p>'
            '<p>Para mim, deu muito certo. A divulgação passou a trazer pedidos de serviço com frequência e, em alguns momentos, a procura foi maior do que eu conseguia atender, e passei serviços para outros profissionais.</p>'
            '<p><b>É isso que quero te mostrar neste guia rápido e prático.</b></p>'
            '<p><small>Relato pessoal. Os resultados variam e não são garantidos.</small></p>\n' + body[b:])
    body = body.replace('<section class="dark" style="padding:46px 0 56px">', '<section class="dark hero" style="padding:46px 0 56px">', 1)

    # troca a seção de valores
    a = body.index('<section class="dark" id="oferta">')
    b = body.index("</section>", a) + len("</section>")
    body = body[:a] + alunos + offer_sec + body[b:]
    # botões de compra levam às ofertas (há 2 preços para escolher)
    body = body.replace('href="@@CHECKOUT@@" data-checkout', 'href="#oferta" ')
    # acréscimos (nada do texto original é removido)
    body = swap(body, '<section class="light">', strip + '<section class="light">')
    body = swap(body, "segue o passo a passo.</span></div>\n</div>", "segue o passo a passo.</span></div>\n</div>\n" + flow)
    body = swap(body, "Anúncio Que Chama Cliente</span> te ensina.</b></p>", "Anúncio Que Chama Cliente</span> te ensina.</b></p>" + vs)
    a = body.index('<h2>Sobre <span class="o">o Lucas</span></h2>')
    a = body.rindex("<section", 0, a)
    body = body[:a] + bonus_html + body[a:]
    return CSS + body
