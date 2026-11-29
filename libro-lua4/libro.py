# Libro 4: "Lúa y Robin, la más pequeña". Genera interior.html y portada.html (cubierta KDP).
import os
import animales as A
import pasatiempos as P
from base import *
from escenas import SCENES, TEXTOS, HIDDEN, csit, robin, acorn, wall, cesta, hilo, sniff
from jardin import snail

# ---- datos editables ---------------------------------------------------
TITULO = 'Lúa y Robin, la más pequeña'
SUBTITULO = 'Un cuento para colorear sobre ser pequeño, ser independiente y dejarse querer'
VOLUMEN = 'Volumen IV'
AUTOR = 'Alex Berruezo'
CREDITO = AUTOR               # linea de la portadilla (ver ESTADO-LUA.md: decision pendiente sobre "ilustraciones")
ANIO = '2026'
PAGINAS_TOTAL = 80            # debe coincidir con el interior generado
GROSOR_PAPEL = 0.002252       # pulgadas por pagina, papel blanco KDP (verificar con la calculadora de KDP)
# -------------------------------------------------------------------------

AQUI = os.path.dirname(os.path.abspath(__file__))


def pagina_titulo():
    s = sun(90, 95, 38) + cloud(540, 40, 140) + cloud(250, 120, 100) + hill(640, 750, 740, 18)
    s += wall(0, 330, 640, 100)
    s += robin(175, 540, 0.42, 'smile')
    s += flower(70, 700, 1.0) + flower(690, 700, 0.9) + grass(300, 700)
    s += csit(430, 715, 0.8, mood='happy') + hera_sit(580, 722, 0.7, 'smile') + csit(690, 705, 0.5, mood='mischief', kind='raspi')
    s += robin(300, 715, 0.5, 'happy') + butterfly(520, 330, 0.7) + snail(110, 735, 0.7)
    return pag(f'''
<div class="center" style="margin-top:.05in">
  <p style="margin:0 0 .04in;font-family:Fraunces;font-weight:700;font-size:15pt;letter-spacing:.18em;text-transform:uppercase">{VOLUMEN} de la serie Lúa</p>
  <h1 style="font-size:55pt;line-height:1.05;-webkit-text-stroke:2px #111;color:#fff">Lúa y Robin,<br>la más pequeña</h1>
  <p style="font-family:Fraunces;font-weight:600;font-style:italic;font-size:16pt;margin:.14in 0 0">{SUBTITULO}</p>
</div>
<div class="art" style="margin-top:.1in">{svg(s, '0 0 750 740')}</div>
<p class="center" style="position:absolute;bottom:.45in;left:0;right:0;font-family:Fraunces;font-weight:600;font-size:14pt">{CREDITO}</p>''')


def pagina_guia1():
    return pag(f'''<div class="note">
<h2>Para las familias</h2>
<p>Este cuento habla de dos cosas que a veces chocan: querer hacerlo todo solo y necesitar a los demás. Robin es muy pequeña y muy independiente, y los mayores a su alrededor tienen una tentación enorme: hacérselo todo. El libro enseña que se puede ayudar sin quitar, y pedir ayuda sin perder la independencia.</p>
<h3>Lo que trabaja cada personaje</h3>
<ul>
<li><b>Robin</b> es menuda, orgullosa y encantadora. Dice «yo sola» muchas veces. Aprende que ser independiente no es no tener a nadie: es decidir ella cuándo y cómo.</li>
<li><b>Lúa</b> observa antes de ayudar. Ofrece su compañía sin hacerle el trabajo.</li>
<li><b>Raspi</b> ofrece ayuda con las mejores intenciones, y descubre que ser grande no sirve para todo.</li>
<li><b>Neu</b> pregunta por los colmillos de Robin con curiosidad y sin burla. Las diferencias se pueden preguntar con cariño.</li>
<li><b>Hera</b> pone palabras a lo que pasa: ayudar no es quitar lo del otro, es hacerlo juntos.</li>
</ul>
<h3>Cuatro ideas que se repiten</h3>
<ul>
<li><b>Ser pequeño no es ser menos.</b> El tamaño no mide lo que vale alguien, ni lo que sabe hacer.</li>
<li><b>Independiente no es sola.</b> Quien decide por sí misma también puede dejarse acompañar.</li>
<li><b>Ayudar sin quitar.</b> Preguntar «¿quieres que te ayude?» antes de hacerlo es un gesto de respeto.</li>
<li><b>Cada uno tiene su sitio.</b> Lo que no cabe en unos, cabe en otros.</li>
</ul>
<p>Robin tampoco tiene colmillos de arriba. En el cuento no es un problema ni un tema: es un rasgo suyo, contado con humor y naturalidad. Si tu hijo o hija tiene alguna particularidad física, puede ser una buena forma de hablar de ello.</p>
<h3>Cómo usarlo, con 5 minutos al día</h3>
<ol>
<li>Leed una escena y preguntad: ¿qué siente Robin? ¿Y quien la mira?</li>
<li>Dejad que coloreen como quieran. Robin puede ser blanca y negra, o de colores.</li>
<li>Terminad con la página «Yo solo, con ayuda»: es la mejor forma de hablar de autonomía.</li>
</ol>
<p>En cada escena se esconde Tato, el caracol. ¡Buscadlo! Al final hay 20 páginas de pasatiempos, impresas por las dos caras: usad lápices o rotuladores finos.</p>
</div>''')


def pagina_guia2():
    return pag(f'''<div class="note">
<h2>Frases y preguntas</h2>
<h3>Frases que ayudan</h3>
<ul>
<li>Si quiere hacerlo todo solo: «Me encanta cómo lo intentas. Si necesitas algo, dímelo».</li>
<li>Si le ayudas y se enfada: «Perdona, me adelanté. La próxima vez te pregunto primero».</li>
<li>Si le dicen pequeño o pequeña: «Eres pequeña de tamaño. Lo que sabes hacer no tiene tamaño».</li>
<li>Si pide ayuda y se siente mal: «Pedir ayuda y hacerlo tú pueden ir juntos».</li>
</ul>
<h3>Preguntas para conversar</h3>
<ul>
<li>¿Por qué quería Robin hacerlo todo sola? ¿A ti te pasa?</li>
<li>¿Qué hizo Lúa para ayudar sin quitarle el trabajo?</li>
<li>¿Quién podía entrar por la rendija? ¿Y quién no?</li>
<li>¿Qué cosa sabes hacer tú que otros no saben?</li>
<li>¿Hay algo que te gustaría hacer solo y aún no puedes? ¿Cómo podemos ayudarte sin hacértelo?</li>
</ul>
<h3>Cuándo buscar ayuda</h3>
<p>Este libro es un apoyo para conversar en casa, no un tratamiento. Si tu hijo lleva semanas triste o muy retraído, evita ir al colegio o sufre burlas o agresiones repetidas, habla con su tutor o tutora y con su pediatra o un psicólogo infantil.</p>
<div class="legal">© {ANIO} {AUTOR}. Todos los derechos reservados. Prohibida la reproducción total o parcial de esta obra sin permiso del autor. Primera edición. {VOLUMEN} de la serie «Lúa».</div>
</div>''')


def pagina_personajes():
    s = f'<text x="375" y="52" {font(44, 700)} fill="#111">Conoce a los amigos</text>'
    s += csit(130, 330, 0.55, mood='happy') + robin(375, 330, 0.62, 'smile') + hera_sit(620, 335, 0.58, 'smile')
    s += csit(250, 655, 0.58, mood='mischief', kind='raspi') + csit(500, 655, 0.58, mood='silly', kind='neu')
    for n, d, x, y in (('Lúa', 'la gatita gris', 130, 378), ('Robin', 'la más pequeña', 375, 378), ('Hera', 'la labradora sabia', 620, 378),
                       ('Raspi', 'la gata parda', 250, 703), ('Neu', 'la gata blanca', 500, 703)):
        s += f'<text x="{x}" y="{y}" {font(34, 700)} fill="#111">{n}</text><text x="{x}" y="{y + 28}" {font(19, 600)} fill="#111">{d}</text>'
    return pag(f'<div class="art">{svg(s, "0 0 750 760")}</div>'
               f'<div class="txt"><p style="font-size:14pt">Y Nuez, la ardilla, y Tilo, el erizo. Tato, el caracol, se esconde en cada escena. ¡Buscadlo!</p></div>')


def pagina_escena(i):
    return pag(f'<div class="art">{svg(SCENES[i]() + snail(*HIDDEN[i], 0.45), "0 0 750 780", marco=True)}</div><div class="txt">{PAW}<p>{TEXTOS[i]}</p></div>')


# ------------------------------------------------------------- actividades
def pagina_solo():
    s = f'<text x="375" y="46" {font(36, 700)} fill="#111">Yo solo, con ayuda</text>'
    for x, t in ((25, 'Lo hago yo solo'), (390, 'Me ayudan')):
        s += f'<rect x="{x}" y="80" width="335" height="400" rx="22" fill="#fff" {ST}/>'
        s += f'<text x="{x + 167}" y="525" {font(26, 700)} fill="#111">{t}</text>'
    s += robin(80, 470, 0.22, 'happy') + csit(640, 470, 0.2, mood='happy') + robin(700, 470, 0.14, 'smile')
    return pag(f'<div class="art">{svg(s, "0 0 750 560")}</div>'
               f'<div class="note"><p style="font-size:14pt;text-align:center"><b>Dibuja en cada cuadro algo que haces solo y algo en lo que te ayudan.</b></p>'
               f'<p style="font-family:Fraunces;font-weight:600;font-size:16pt;margin-top:.15in">Algo que me gustaría aprender a hacer solo o sola:</p>'
               f'<div class="line"></div><div class="line"></div></div>')


def pagina_aprendizaje():
    filas = [('lua', 'happy', 'Lúa aprendió a ayudar sin quitar lo de los demás.'),
             ('robin', 'smile', 'Robin aprendió que puede ser independiente y tener amigas.'),
             ('raspi', 'mischief', 'Raspi aprendió que ser grande no sirve para todo.'),
             ('neu', 'silly', 'Neu aprendió a preguntar con cariño y sin burla.'),
             ('hera', 'smile', 'Hera nos recordó que ayudar es hacerlo juntas.')]
    filas_html = ''
    for kind, mood, texto in filas:
        if kind == 'hera':
            icon = svg(hera_sit(60, 112, 0.34, 'smile'), '0 0 120 120', False, .95)
        else:
            icon = svg(f'<g transform="translate(60,62) scale(0.5)">{cat_head(0.5, mood, 0, False, kind)}</g>', '0 0 120 120', False, .95)
        filas_html += (f'<div style="display:flex;align-items:center;gap:.15in;border:3px solid #111;border-radius:.2in;padding:.05in .15in;margin-bottom:.1in">'
                       f'<div style="width:.95in;flex:none">{icon}</div>'
                       f'<div style="font-family:Fraunces;font-weight:600;font-size:15pt;line-height:1.28">{texto}</div></div>')
    return pag(f'<h2 class="center" style="font-size:28pt;margin-top:.05in">¿Qué aprendió cada amigo?</h2>'
               f'<p class="center" style="font-size:13pt;margin:.08in 0 .18in;font-family:Nunito;font-weight:700">Colorea a cada amigo y lee en voz alta lo que aprendió.</p>'
               f'{filas_html}'
               f'<p style="font-family:Fraunces;font-weight:600;font-size:16pt;margin-top:.12in">Y tú, ¿qué has aprendido?</p><div class="line"></div>')


def pagina_cabe():
    s = f'<text x="375" y="46" {font(34, 700)} fill="#111">¿Quién cabe por la rendija?</text>'
    s += f'<rect x="40" y="80" width="670" height="220" rx="12" fill="#fff" {ST}/>'
    anchos = [40, 80, 120, 170]
    xs = [110, 270, 430, 590]
    for x, w in zip(xs, anchos):
        s += f'<path d="M{x - w / 2},300 L{x - w / 2},{300 - 70} Q{x},{300 - 70 - w * .5} {x + w / 2},{300 - 70} L{x + w / 2},300 Z" fill="#fff" {ST}/>'
        s += f'<circle cx="{x}" cy="335" r="9" fill="#fff" {ST}/>'
    figs = [(robin(110, 640, 0.42, 'happy'), 110), (squirrel(270, 640, 0.7, 'happy'), 270), (csit(430, 640, 0.42, mood='mischief', kind='raspi'), 430), (hera_sit(595, 640, 0.5, 'smile'), 595)]
    for f, x in figs:
        s += f + f'<circle cx="{x}" cy="440" r="9" fill="#fff" {ST}/>'
    return pag(f'<div class="art">{svg(s, "0 0 750 660")}</div>'
               f'<div class="txt"><p style="font-size:13pt;font-family:Nunito;font-weight:700">Une cada amigo con una rendija por la que pueda pasar. Cada uno cabe en una distinta. Respuesta para adultos: lo que cabe por la más estrecha, cabe por todas; Hera solo cabe por la más ancha.</p></div>')


def pagina_hilo():
    s = f'<text x="375" y="46" {font(36, 700)} fill="#111">Mi hilo de amigos</text>'
    pts = [(375, 330), (130, 170), (620, 170), (130, 500), (620, 500)]
    for (x, y) in pts[1:]:
        s += hilo(375, 330, x, y, 20)
    for i, (x, y) in enumerate(pts):
        r = 90 if i == 0 else 70
        s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" {ST}/>'
    s += f'<text x="375" y="338" {font(26, 700)} fill="#111">Yo</text>'
    s += heart(375, 590, 0.3)
    return pag(f'<div class="art">{svg(s, "0 0 750 620")}</div>'
               f'<div class="txt" style="text-align:left"><p style="font-size:14pt;font-family:Nunito;font-weight:700">Dibújate en el centro y dibuja a cuatro personas que te acompañan. Escribe sus nombres:</p><div class="line"></div></div>')


def pagina_pequeno():
    s = f'<text x="375" y="46" {font(34, 700)} fill="#111">Lo pequeño también cuenta</text>'
    for i, t in enumerate(('una cosa pequeña', 'otra más pequeña', 'la más pequeña')):
        x = 30 + i * 240
        s += f'<rect x="{x}" y="90" width="220" height="{360 - i * 70}" rx="18" fill="#fff" {ST} stroke-dasharray="2 12"/>'
        s += f'<text x="{x + 110}" y="{480 - i * 70}" {font(20, 700)} fill="#111">{t}</text>'
    s += acorn(130, 540, 1.4) + snail(375, 580, 0.9) + sprout(620, 580, 0.9)
    return pag(f'<div class="art">{svg(s, "0 0 750 620")}</div>'
               f'<div class="txt" style="text-align:left"><p style="font-size:14pt;font-family:Nunito;font-weight:700">Dibuja tres cosas pequeñas que te gusten o que sean muy importantes. ¿Cuál es la más importante para ti?</p><div class="line"></div></div>')


def pagina_diploma():
    s = f'<rect x="20" y="20" width="710" height="660" rx="30" fill="none" {ST} stroke-width="8"/>'
    s += f'<rect x="42" y="42" width="666" height="616" rx="20" fill="none" {ST} stroke-dasharray="3 12"/>'
    s += star(95, 100, 24) + star(655, 100, 24)
    s += outlined_text(375, 150, 'DIPLOMA', 80)
    s += f'<text x="375" y="198" {font(24, 600)} fill="#111">de amigo o amiga independiente</text>'
    s += f'<path d="M150,290 L600,290" {ST} stroke-width="4"/><text x="375" y="325" {font(21, 600)} fill="#111">(escribe aquí tu nombre)</text>'
    prom = ['Haré solo lo que pueda y aceptaré ayuda si la necesito.', 'Ayudaré a los demás sin quitarles lo suyo.', 'Preguntaré con cariño y no me reiré de nadie.']
    for i, p in enumerate(prom):
        s += star(95, 392 + i * 50, 13) + f'<text x="122" y="{399 + i * 50}" {font(21, 600, "start")} fill="#111">{p}</text>'
    s += f'<g transform="translate(140,575) scale(.3)">{cat_head(.3, "smile", 0, False, "robin")}</g><g transform="translate(610,575) scale(.3)">{cat_head(.3, "happy")}</g>'
    s += f'<path d="M230,610 L370,610 M390,610 L530,610" {ST} stroke-width="4"/><text x="300" y="640" {font(18, 600)} fill="#111">Mi firma</text><text x="460" y="640" {font(18, 600)} fill="#111">Un adulto que me quiere</text>'
    return pag(f'<div style="margin-top:.35in">{svg(s, "0 0 750 700")}</div>')


def pasatiempos():
    P.ADIV[1] = ('Soy pequeña y redonda, con sombrero marrón. La ardilla me guarda para el invierno.', 'La bellota')
    cast = [dict(name='Lúa', fig=lambda cx, g, s: csit(cx, g, s, mood='happy'), h=402, like='pez'),
            dict(name='Robin', fig=lambda cx, g, s: csit(cx, g, s, mood='smile', kind='robin'), h=402, like='ovillo'),
            dict(name='Hera', fig=lambda cx, g, s: hera_sit(cx, g, s, 'smile'), h=335, like='hueso'),
            dict(name='Nuez', fig=lambda cx, g, s: squirrel(cx, g, s, 'happy'), h=300, like='bellota')]
    sombra_cast = [dict(name='Robin', fig=lambda cx, g, s: csit(cx, g, s, mood='smile', kind='robin'), h=402),
                   dict(name='Hera', fig=lambda cx, g, s: hera_sit(cx, g, s, 'smile'), h=335),
                   dict(name='Nuez', fig=lambda cx, g, s: squirrel(cx, g, s, 'happy'), h=300),
                   dict(name='Pipa', fig=lambda cx, g, s: bird(cx, g, s, 'happy'), h=150)]
    cfg = dict(cast=cast, sombra_cast=sombra_cast, hat_name='Robin', words=['LUA', 'ROBIN', 'NEU', 'HERA', 'RASPI', 'NUEZ', 'BELLOTA', 'AMIGAS'],
               head_main=lambda cx, cy, s, mood: f'<g transform="translate({cx},{cy}) scale({s})">{cat_head(s, mood)}</g>',
               head_hat=lambda cx, cy, s: f'<g transform="translate({cx},{cy}) scale({s})">{cat_head(s, "happy", 0, False, "robin")}</g>',
               hero_sit=lambda cx, g, s, mood: csit(cx, g, s, mood=mood),
               story=[SCENES[0], SCENES[7], SCENES[11], SCENES[15]],
               retos=['Haz tú solo algo que sueles pedir que te hagan.', 'Pregunta «¿quieres que te ayude?» antes de ayudar.', 'Pide ayuda con una frase educada.',
                      'Busca algo pequeño y obsérvalo con calma.', 'Mide con tu mano algo muy pequeño.', 'Ayuda a alguien a hacer algo, sin hacérselo.',
                      'Dile a alguien algo que hace muy bien.', 'Cuenta hasta diez antes de decir «yo solo».', 'Dibuja a un amigo mayor y a uno más pequeño que tú.',
                      'Da las gracias a alguien que te ayudó.'],
               extra=dict(bee=bee, snail=snail, tin_can=tin_can, rocks=rocks, sprout=sprout, leaf=leaf))
    out = P.build(cfg, TITULO)
    rep = {'Mandala del jardín': 'Mandala de primavera', 'Diez retos de jardín': 'Diez retos de independencia',
           'Valen el jardín, el parque o un paseo.': 'Podéis hacerlos en casa, en el cole o en la calle.'}
    res = []
    for h in out:
        for a_, b_ in rep.items():
            h = h.replace(a_, b_)
        res.append(h)
    return res


def interior():
    p = [pagina_titulo(), BLANCO, pagina_guia1(), pagina_guia2(), pagina_personajes(), BLANCO]
    for i in range(len(SCENES)):
        p += [pagina_escena(i), BLANCO]
    p += [pagina_solo(), BLANCO, pagina_aprendizaje(), BLANCO, pagina_cabe(), BLANCO, pagina_hilo(), BLANCO,
          pagina_pequeno(), BLANCO, pagina_diploma(), BLANCO] + pasatiempos()
    assert len(p) == PAGINAS_TOTAL, len(p)
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{TITULO}</title><style>{CSS}</style></head><body>{"".join(p)}</body></html>'


# ----------------------------------------------------------------- cubierta
def _geom():
    spine = PAGINAS_TOTAL * GROSOR_PAPEL
    Wi, Hi = 2 * 8.5 + spine + 0.25, 11.25
    u = 100
    Wu, Hu = round(Wi * u), round(Hi * u)
    sx, sw = round((0.125 + 8.5) * u), round(spine * u)
    return spine, Wi, Hi, u, Wu, Hu, sx, sw, sx + sw


CONTRA = ['Volumen IV de la serie Lúa', 'Robin es blanca y negra, muy menuda, no tiene', 'colmillos de arriba y lo hace todo ella sola.',
          'Hasta que las bellotas de Nuez ruedan bajo el', 'cobertizo, por una rendija donde solo cabe', 'alguien muy pequeña. Un cuento sobre ser',
          'independiente, ser pequeña y dejarse querer.', 'Con guía para familias.']


def _html(s, Wi, Hi, Wu, Hu):
    css = CSS.replace('@page{size:8.5in 11in;margin:0}', '@page{size:%.4fin %.4fin;margin:0}' % (Wi, Hi))
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{css}body{{margin:0}} '
            f'svg{{width:{Wi:.4f}in;height:{Hi:.4f}in;display:block}}</style></head><body>'
            f'<svg viewBox="0 0 {Wu} {Hu}" xmlns="http://www.w3.org/2000/svg">{s}</svg></body></html>')


def cubierta_acuarela():
    """Cubierta con ilustraciones en acuarela (arte/), misma maqueta que el volumen II."""
    spine, Wi, Hi, u, Wu, Hu, sx, sw, fx = _geom()
    cx0, bx0 = fx + 425, 12 + 425
    tinta, crema = '#3a2a1e', '#fffaf0'
    s = f'<image href="arte/contraportada-acuarela.jpg" x="0" y="0" width="{sx}" height="{Hu}" preserveAspectRatio="xMidYMid slice"/>'
    s += f'<image href="arte/portada-acuarela.jpg" x="{fx}" y="0" width="{Wu - fx}" height="{Hu}" preserveAspectRatio="xMidYMid slice"/>'
    s += f'<rect x="{sx}" y="0" width="{sw}" height="{Hu}" fill="#c9a8d4"/>'
    halo = f'stroke="{crema}" stroke-width="10" stroke-opacity=".85" paint-order="stroke" stroke-linejoin="round"'
    s += f'<text x="{cx0}" y="120" font-family="Fraunces" font-weight="700" font-size="30" fill="{tinta}" {halo} text-anchor="middle" letter-spacing="9">VOLUMEN IV</text>'
    s += f'<text x="{cx0}" y="222" font-family="Fraunces" font-weight="700" font-size="96" fill="{tinta}" {halo} text-anchor="middle">Lúa y Robin,</text>'
    s += f'<text x="{cx0}" y="318" font-family="Fraunces" font-weight="700" font-size="84" fill="#b5562b" {halo} text-anchor="middle">la más pequeña</text>'
    s += f'<rect x="{cx0 - 285}" y="342" width="570" height="48" rx="24" fill="{crema}" fill-opacity=".9"/>'
    s += f'<text x="{cx0}" y="374" font-family="Fraunces" font-weight="600" font-size="23" text-anchor="middle" fill="{tinta}">Para colorear · 4 a 8 años · Con guía para familias</text>'
    s += f'<rect x="{cx0 - 170}" y="968" width="340" height="56" rx="28" fill="{crema}" fill-opacity=".88"/>'
    s += f'<text x="{cx0}" y="1006" font-family="Fraunces" font-weight="700" font-size="32" text-anchor="middle" fill="{tinta}">{AUTOR}</text>'
    s += f'<rect x="{bx0 - 350}" y="165" width="700" height="400" rx="26" fill="{crema}" fill-opacity=".92"/>'
    for i, l in enumerate(CONTRA):
        s += f'<text x="{bx0}" y="{210 + i * 39 + (8 if i else 0)}" font-family="Fraunces" font-weight="{700 if i in (0, 7) else 600}" font-size="{27 if i == 0 else 24}" text-anchor="middle" fill="{tinta}">{l}</text>'
    s += f'<rect x="{round((0.125 + 8.5 - 0.25 - 2) * u)}" y="{round((0.125 + 11 - 0.25 - 1.2) * u)}" width="200" height="120" fill="#fff"/>'
    return _html(s, Wi, Hi, Wu, Hu)


if __name__ == '__main__':
    open(os.path.join(AQUI, 'interior.html'), 'w').write(interior())
    assert os.path.exists(os.path.join(AQUI, 'arte', 'portada-acuarela.jpg')), 'Falta arte/portada-acuarela.jpg (cubierta en acuarela)'
    open(os.path.join(AQUI, 'portada.html'), 'w').write(cubierta_acuarela())
    print('ok', PAGINAS_TOTAL, 'paginas; lomo %.3f in' % (PAGINAS_TOTAL * GROSOR_PAPEL))
