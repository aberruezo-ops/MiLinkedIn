# Libro 4: "Lúa y la Navidad". Genera interior.html y portada.html (cubierta KDP).
import os
import animales as A
import pasatiempos as P
from base import *
from escenas import SCENES, TEXTOS, HIDDEN, csit, robin, abeto, regalo, luces, copos, nieve, zzz, musgo, mesa
from animales import bird

# ---- datos editables ---------------------------------------------------
TITULO = 'Lúa y la Navidad'
SUBTITULO = 'Un cuento para colorear sobre dar, compartir y no dejar a nadie solo'
VOLUMEN = 'Volumen IV'
AUTOR = 'Alex Berruezo'
CREDITO = AUTOR               # linea de la portadilla (ver ESTADO-LUA.md: decision pendiente sobre "ilustraciones")
ANIO = '2026'
PAGINAS_TOTAL = 80            # debe coincidir con el interior generado
GROSOR_PAPEL = 0.002252       # pulgadas por pagina, papel blanco KDP (verificar con la calculadora de KDP)
# -------------------------------------------------------------------------

AQUI = os.path.dirname(os.path.abspath(__file__))


def pagina_titulo():
    s = moon(650, 80, 40) + star(100, 90, 16) + star(250, 150, 12) + twinkle(480, 60, 1.0) + cloud(60, 160, 130) + hill(640, 750, 740, 18) + nieve(20, 740, 640)
    s += abeto(375, 640, 0.95)
    s += csit(130, 715, 0.75, mood='joy') + robin(250, 715, 0.5, 'happy') + hera_sit(560, 722, 0.7, 'smile') + csit(660, 705, 0.5, mood='mischief', kind='raspi')
    s += regalo(330, 720, 0.5) + regalo(430, 725, 0.4) + copos([(80, 300), (700, 300), (200, 420), (560, 440)], 1.3)
    return pag(f'''
<div class="center" style="margin-top:.05in">
  <p style="margin:0 0 .04in;font-family:Fraunces;font-weight:700;font-size:15pt;letter-spacing:.18em;text-transform:uppercase">{VOLUMEN} de la serie Lúa</p>
  <h1 style="font-size:55pt;line-height:1.05;-webkit-text-stroke:2px #111;color:#fff">Lúa y<br>la Navidad</h1>
  <p style="font-family:Fraunces;font-weight:600;font-style:italic;font-size:16pt;margin:.14in 0 0">{SUBTITULO}</p>
</div>
<div class="art" style="margin-top:.1in">{svg(s, '0 0 750 740')}</div>
<p class="center" style="position:absolute;bottom:.45in;left:0;right:0;font-family:Fraunces;font-weight:600;font-size:14pt">{CREDITO}</p>''')


def pagina_guia1():
    return pag(f'''<div class="note">
<h2>Para las familias</h2>
<p>La Navidad es una época llena de ilusión, y también de comparaciones, prisas y ausencias. Este cuento habla de lo que de verdad se queda: dar con cariño, aunque sea poco, y hacer sitio a quien está solo. Se puede leer en diciembre o en cualquier época del año.</p>
<h3>Lo que trabaja cada personaje</h3>
<ul>
<li><b>Lúa</b> quiere hacer un regalo a cada amigo y se compara con los regalos enormes que ve. Aprende que un regalo no vale por lo que mide.</li>
<li><b>Robin</b> consuela a Lúa desde su tamaño: lo pequeño se quiere mucho.</li>
<li><b>Raspi</b> y <b>Neu</b> regalan lo que saben hacer: un dibujo a escondidas y una función de risas.</li>
<li><b>Hera</b> pone palabras a lo importante, sin sermones.</li>
<li><b>Trébol</b> está sola esta noche. La escena abre la conversación sobre quien no tiene con quién celebrar.</li>
<li><b>Tilo</b> duerme. Los erizos hibernan en invierno y no hay que despertarlos: cuidar a veces es dejar descansar.</li>
</ul>
<h3>Cuatro ideas que se repiten</h3>
<ul>
<li><b>Los mejores regalos se hacen con cariño.</b> El tiempo y la atención también son regalos.</li>
<li><b>Compararse duele.</b> Siempre hay alguien con algo más grande. Lo que importa es lo que quiere decir lo que das.</li>
<li><b>Nadie se queda sin mesa.</b> Compartir lo que tenemos con quien está solo es el verdadero espíritu de estas fiestas.</li>
<li><b>Cuidar también es respetar.</b> Dejar dormir a quien duerme es una forma de querer.</li>
</ul>
<p>Cada familia celebra a su manera o no celebra, y hay Navidades con una silla vacía. El cuento trata del invierno, las luces y las ganas de estar juntos, y se puede adaptar a lo que vivís en casa.</p>
<h3>Cómo usarlo, con 5 minutos al día</h3>
<ol>
<li>Leed una escena y preguntad: ¿qué siente Lúa? ¿Qué le diríais?</li>
<li>Dejad que coloreen como quieran. El abeto puede ser verde, azul o de purpurina.</li>
<li>Terminad con «Una estrella para ti»: escribid algo bonito a alguien.</li>
</ol>
<p>En cada escena se esconde Rojillo, el petirrojo. ¡Buscadlo! Al final hay 20 páginas de pasatiempos, impresas por las dos caras: usad lápices o rotuladores finos.</p>
</div>''')


def pagina_guia2():
    return pag(f'''<div class="note">
<h2>Frases y preguntas</h2>
<h3>Frases que ayudan</h3>
<ul>
<li>Si se compara con otros regalos: «Lo que has hecho tú tiene algo que nadie más puede regalar: eres tú».</li>
<li>Si pide mucho: «¿Y qué podemos regalar nosotros con nuestras manos?».</li>
<li>Si alguien está solo: «¿Le invitamos a venir con nosotros?».</li>
<li>Si echa de menos a alguien que ya no está: «Se puede echar de menos y estar contentos a la vez».</li>
</ul>
<h3>Preguntas para conversar</h3>
<ul>
<li>¿Por qué se puso triste Lúa? ¿Te ha pasado alguna vez?</li>
<li>¿Qué regaló cada amigo? ¿Cuál es el que más te gusta?</li>
<li>¿Por qué no despertaron a Tilo? ¿Qué hicieron por él?</li>
<li>¿Quién estaba solo en Nochebuena? ¿Qué hizo Lúa?</li>
<li>¿A quién le harías tú una estrella con una frase bonita?</li>
</ul>
<h3>Cuándo buscar ayuda</h3>
<p>Este libro es un apoyo para conversar en casa, no un tratamiento. Si tu hijo lleva semanas triste o muy retraído, evita ir al colegio o sufre burlas o agresiones repetidas, habla con su tutor o tutora y con su pediatra o un psicólogo infantil.</p>
<p style="font-size:11.5pt">Lo que se cuenta de los erizos es cierto: hibernan en invierno y despertarlos les hace gastar fuerzas que necesitan. Si ves uno en el suelo de día en pleno invierno, o herido, avisa a un adulto: puede necesitar un centro de recuperación de fauna.</p>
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
               f'<div class="txt"><p style="font-size:14pt">Y Nuez, Pipa, Trébol y Tilo, que duerme todo el invierno. Rojillo, el petirrojo, se esconde en cada escena. ¡Buscadlo!</p></div>')


def pagina_escena(i):
    return pag(f'<div class="art">{svg(SCENES[i]() + bird(HIDDEN[i][0], HIDDEN[i][1], 0.3, "happy"), "0 0 750 780", marco=True)}</div><div class="txt">{PAW}<p>{TEXTOS[i]}</p></div>')


# ------------------------------------------------------------- actividades
def pagina_regalos():
    s = f'<text x="375" y="46" {font(34, 700)} fill="#111">Regalos que no se compran</text>'
    for i, t in enumerate(('un abrazo', 'una canción', 'un dibujo')):
        x = 25 + i * 245
        s += f'<rect x="{x}" y="80" width="225" height="330" rx="22" fill="#fff" {ST} stroke-dasharray="2 12"/>'
        s += regalo(x + 112, 330, 1.2) + f'<text x="{x + 112}" y="445" {font(28, 700)} fill="#111">{t}</text>'
    return pag(f'<div class="art">{svg(s, "0 0 750 480")}</div>'
               f'<div class="note"><p style="font-size:14pt;text-align:center"><b>Dibuja en cada cuadro cómo sería ese regalo.</b></p>'
               f'<p style="font-family:Fraunces;font-weight:600;font-size:16pt;margin-top:.15in">Un regalo que quiero hacer con mis manos y para quién:</p>'
               f'<div class="line"></div><div class="line"></div><div class="line"></div></div>')


def pagina_aprendizaje():
    filas = [('lua', 'happy', 'Lúa aprendió que un regalo no vale por lo que mide.'),
             ('robin', 'smile', 'Robin aprendió que lo pequeño también se quiere mucho.'),
             ('raspi', 'mischief', 'Raspi aprendió a regalar con un dibujo hecho a escondidas.'),
             ('neu', 'silly', 'Neu aprendió que una risa es un regalo.'),
             ('hera', 'smile', 'Hera nos recordó que cuidar a veces es dejar dormir.')]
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


def pagina_estrella():
    s = f'<text x="375" y="46" {font(36, 700)} fill="#111">Una estrella para ti</text>'
    s += star(375, 330, 290) + f'<text x="375" y="330" {font(26, 600)} fill="#111">Escribe aquí algo bonito</text>'
    s += star(70, 130, 30) + star(680, 130, 30) + star(70, 590, 22) + star(680, 590, 22)
    return pag(f'<div class="art">{svg(s, "0 0 750 640")}</div>'
               f'<div class="txt" style="text-align:left"><p style="font-size:15pt;font-family:Nunito;font-weight:700">Para: ____________________ &nbsp; De: ____________________</p>'
               f'<p style="font-size:13pt;font-family:Nunito">Escribe una frase bonita para alguien, colorea la estrella y recórtala con un adulto.</p></div>')


def pagina_arbol():
    s = f'<text x="375" y="46" {font(36, 700)} fill="#111">Adorna el árbol</text>'
    s += abeto(375, 640, 1.65, False)
    for x, y in ((300, 460), (450, 430), (370, 330), (260, 540), (490, 540), (375, 230)):
        s += f'<circle cx="{x}" cy="{y}" r="16" fill="#fff" {ST} stroke-dasharray="3 6"/>'
    s += regalo(120, 640, 0.9) + regalo(640, 640, 0.9) + copos([(100, 200), (650, 220), (130, 350), (630, 400)], 1.4)
    return pag(f'<div class="art">{svg(s, "0 0 750 660")}</div>'
               f'<div class="txt"><p style="font-size:14pt;font-family:Nunito;font-weight:700">Dibuja luces, estrellas, bolas y regalos. Pon debajo los regalos que has hecho tú.</p></div>')


def pagina_invierno():
    s = f'<text x="375" y="46" {font(34, 700)} fill="#111">Cuida a los animales en invierno</text>'
    s += bowl(150, 250, 2.0) + leaf_pile(375, 260, 1.4) + abeto(610, 260, 0.6, False)
    s += bird(610, 250, 0.9, 'happy') if False else ''
    tips = ['Pon un plato de agua y rompe el hielo si se congela.', 'A los pájaros, semillas y frutos secos sin sal. Nunca pan.',
            'Deja un rincón con hojas secas y ramas: es casa para erizos y bichitos.', 'Si ves un erizo dormido, no lo toques ni lo despiertes.',
            'Si ves uno herido, o en el suelo de día en pleno invierno, avisa a un adulto: puede necesitar un centro de recuperación de fauna.']
    lis = ''.join(f'<li style="margin:.07in 0">{t}</li>' for t in tips)
    return pag(f'<div class="art">{svg(s, "0 0 750 290")}</div><div class="note"><ul style="margin-top:.15in;font-size:15pt">{lis}</ul>'
               f'<p style="font-size:12pt">Colorea los dibujos. Cuidar a los animales cuando hace frío también es un regalo.</p></div>')


def pagina_diploma():
    s = f'<rect x="20" y="20" width="710" height="660" rx="30" fill="none" {ST} stroke-width="8"/>'
    s += f'<rect x="42" y="42" width="666" height="616" rx="20" fill="none" {ST} stroke-dasharray="3 12"/>'
    s += star(95, 100, 24) + star(655, 100, 24)
    s += outlined_text(375, 150, 'DIPLOMA', 80)
    s += f'<text x="375" y="198" {font(24, 600)} fill="#111">de buen regalador o buena regaladora</text>'
    s += f'<path d="M150,290 L600,290" {ST} stroke-width="4"/><text x="375" y="325" {font(21, 600)} fill="#111">(escribe aquí tu nombre)</text>'
    prom = ['Haré regalos con mis manos y con mi cariño.', 'Haré sitio en mi mesa a quien esté solo.', 'Cuidaré a quien duerme y a quien tiene frío.']
    for i, p in enumerate(prom):
        s += star(100, 392 + i * 50, 13) + f'<text x="130" y="{399 + i * 50}" {font(23, 600, "start")} fill="#111">{p}</text>'
    s += f'<g transform="translate(140,575) scale(.3)">{cat_head(.3, "joy")}</g><g transform="translate(610,575) scale(.3)">{cat_head(.3, "smile", 0, False, "robin")}</g>'
    s += f'<path d="M230,610 L370,610 M390,610 L530,610" {ST} stroke-width="4"/><text x="300" y="640" {font(18, 600)} fill="#111">Mi firma</text><text x="460" y="640" {font(18, 600)} fill="#111">Un adulto que me quiere</text>'
    return pag(f'<div style="margin-top:.35in">{svg(s, "0 0 750 700")}</div>')


def pasatiempos():
    P.ADIV[1] = ('Blanca cae del cielo y no es de algodón. Cubre jardines, y si la tocas, está fría.', 'La nieve')
    P.ADIV[4] = ('Tengo hojas verdes todo el año y en Navidad me llenan de luces, bolas y una estrella.', 'El abeto')
    P.LIKE['hojas'] = lambda x, y: leaf_pile(x, y + 40, 0.75)
    cast = [dict(name='Lúa', fig=lambda cx, g, s: csit(cx, g, s, mood='happy'), h=402, like='pez'),
            dict(name='Robin', fig=lambda cx, g, s: csit(cx, g, s, mood='smile', kind='robin'), h=402, like='ovillo'),
            dict(name='Tilo', fig=lambda cx, g, s: tilo(cx, g, s, 'sleep'), h=250, like='hojas'),
            dict(name='Nuez', fig=lambda cx, g, s: squirrel(cx, g, s, 'happy'), h=300, like='bellota')]
    sombra_cast = [dict(name='Tilo', fig=lambda cx, g, s: tilo(cx, g, s, 'happy'), h=250),
                   dict(name='Hera', fig=lambda cx, g, s: hera_sit(cx, g, s, 'smile'), h=335),
                   dict(name='Nuez', fig=lambda cx, g, s: squirrel(cx, g, s, 'happy'), h=300),
                   dict(name='Pipa', fig=lambda cx, g, s: bird(cx, g, s, 'happy'), h=150)]
    cfg = dict(cast=cast, sombra_cast=sombra_cast, hat_name='Lúa', words=['LUA', 'NAVIDAD', 'ESTRELLA', 'REGALO', 'TILO', 'NIEVE', 'LUCES', 'AMIGOS'],
               head_main=lambda cx, cy, s, mood: f'<g transform="translate({cx},{cy}) scale({s})">{cat_head(s, mood)}</g>',
               head_hat=lambda cx, cy, s: f'<g transform="translate({cx},{cy}) scale({s})">{cat_head(s, "joy")}</g>',
               hero_sit=lambda cx, g, s, mood: csit(cx, g, s, mood=mood),
               story=[SCENES[0], SCENES[4], SCENES[10], SCENES[15]],
               retos=['Haz un regalo con tus manos para alguien.', 'Escribe una frase bonita en una estrella de papel.', 'Invita a jugar o a merendar a alguien que esté solo.',
                      'Canta un villancico, aunque desafines.', 'Ayuda a poner la mesa.', 'Da las gracias antes de comer.',
                      'Pon un plato de agua para los animales.', 'Guarda un juguete para regalarlo a quien lo necesite.', 'Pide a una persona mayor que te cuente una historia.',
                      'Da un abrazo largo a alguien que quieres.'],
               extra=dict(bee=bee, snail=snail, tin_can=tin_can, rocks=rocks, sprout=sprout, leaf=leaf))
    out = P.build(cfg, TITULO)
    rep = {'Mandala del jardín': 'Mandala de nieve', 'Diez retos de jardín': 'Diez retos de Navidad',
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
    p += [pagina_regalos(), BLANCO, pagina_aprendizaje(), BLANCO, pagina_estrella(), BLANCO, pagina_arbol(), BLANCO,
          pagina_invierno(), BLANCO, pagina_diploma(), BLANCO] + pasatiempos()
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


CONTRA = ['Volumen IV de la serie Lúa', 'Lúa quiere hacer un regalo a cada amigo,', 'pero no tiene dinero ni tienda. Entre estrellas',
          'de papel, un erizo que duerme todo el invierno', 'y una conejita que esta noche está sola,', 'descubre que el mejor regalo es compartir y',
          'no dejar a nadie solo.', 'Con guía para familias.']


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
    s += f'<rect x="{sx}" y="0" width="{sw}" height="{Hu}" fill="#a8322d"/>'
    halo = f'stroke="{crema}" stroke-width="10" stroke-opacity=".85" paint-order="stroke" stroke-linejoin="round"'
    s += f'<text x="{cx0}" y="120" font-family="Fraunces" font-weight="700" font-size="30" fill="{tinta}" {halo} text-anchor="middle" letter-spacing="9">VOLUMEN IV</text>'
    s += f'<text x="{cx0}" y="222" font-family="Fraunces" font-weight="700" font-size="96" fill="{tinta}" {halo} text-anchor="middle">Lúa y</text>'
    s += f'<text x="{cx0}" y="318" font-family="Fraunces" font-weight="700" font-size="96" fill="#a8322d" {halo} text-anchor="middle">la Navidad</text>'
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
