# Libro 6: "Lúa y Linda". Genera interior.html y portada.html (cubierta KDP).
import os
import animales as A
import pasatiempos as P
from base import *
from escenas import SCENES, TEXTOS, HIDDEN, csit, linda, robin, hormiga, cojin, saco, reloj, charco, tarta, golondrina, acorn, verja, papel, paw
from animales import bird

# ---- datos editables ---------------------------------------------------
TITULO = 'Lúa y Linda'
SUBTITULO = 'Un cuento para colorear sobre ser buena y saber decir que no'
VOLUMEN = 'Volumen VI'
AUTOR = 'Alex Berruezo'
CREDITO = AUTOR               # linea de la portadilla (ver ESTADO-LUA.md: decision pendiente sobre "ilustraciones")
ANIO = '2026'
PAGINAS_TOTAL = 80            # debe coincidir con el interior generado
GROSOR_PAPEL = 0.002252       # pulgadas por pagina, papel blanco KDP (verificar con la calculadora de KDP)
# -------------------------------------------------------------------------

AQUI = os.path.dirname(os.path.abspath(__file__))


def pagina_titulo():
    s = sun(90, 95, 38) + cloud(520, 50, 140) + hill(640, 750, 740, 18)
    s += verja(10, 740, 640, 130, hueco=560)
    for x, y, k, f in ((200, 190, 1.0, 1), (330, 150, 0.9, 1), (460, 210, 1.0, -1), (600, 150, 0.9, -1)):
        s += golondrina(x, y, k, f)
    s += linda(260, 718, 0.95, 'joy', wave=True) + csit(120, 715, 0.65, mood='happy') + hera_sit(560, 725, 0.65, 'smile') + csit(430, 715, 0.5, mood='mischief', kind='raspi') + csit(680, 705, 0.45, mood='silly', kind='neu')
    s += flower(60, 735, 0.9) + hormiga(380, 740, 0.8)
    return pag(f'''
<div class="center" style="margin-top:.05in">
  <p style="margin:0 0 .04in;font-family:Fraunces;font-weight:700;font-size:15pt;letter-spacing:.18em;text-transform:uppercase">{VOLUMEN} de la serie Lúa</p>
  <h1 style="font-size:55pt;line-height:1.05;-webkit-text-stroke:2px #111;color:#fff">Lúa y Linda</h1>
  <p style="font-family:Fraunces;font-weight:600;font-style:italic;font-size:16pt;margin:.14in 0 0">{SUBTITULO}</p>
</div>
<div class="art" style="margin-top:.1in">{svg(s, '0 0 750 740')}</div>
<p class="center" style="position:absolute;bottom:.45in;left:0;right:0;font-family:Fraunces;font-weight:600;font-size:14pt">{CREDITO}</p>''')


def pagina_guia1():
    return pag(f'''<div class="note">
<h2>Para las familias</h2>
<p>Hay niños y niñas muy buenos, de los que siempre dicen que sí y que acaban agotados sin saber lo que quieren. Este cuento habla de ellos, y también de quienes piden sin preguntar. Enseña que se puede ser muy bueno y decir que no, con cariño.</p>
<h3>Lo que trabaja cada personaje</h3>
<ul>
<li><b>Linda</b> sale a recibir a todo el mundo y no sabe decir que no. Aprende que cuidarse no es ser mala.</li>
<li><b>Lúa</b> se da cuenta y pregunta, sin sermonear: «¿Cuántas veces has dicho que sí hoy?».</li>
<li><b>Hera</b> pone palabras: decir que no con cariño es cuidarte para poder cuidar a los demás.</li>
<li><b>Raspi, Neu, Nuez y Pipa</b> piden sin preguntar si el otro puede. Aprenden a pedir por favor y a aceptar un no.</li>
</ul>
<h3>Cuatro ideas que se repiten</h3>
<ul>
<li><b>Ser bueno no es decir que sí a todo.</b> Quien siempre dice que sí acaba cansado y sin tiempo para lo suyo.</li>
<li><b>Un no con cariño cuida.</b> Cuidarse permite seguir cuidando a los demás.</li>
<li><b>Un no también se respeta.</b> Quien lo recibe puede dar las gracias en lugar de enfadarse.</li>
<li><b>Un sí vale más</b> cuando se puede decir que no.</li>
</ul>
<p>Este cuento sirve además para hablar de decir que no a un abrazo, un beso, un juego o un secreto que no gusta, y de contar a un adulto de confianza cualquier cosa que haga sentir mal. Es su cuerpo y son sus ganas.</p>
<h3>Cómo usarlo, con 5 minutos al día</h3>
<ol>
<li>Leed una escena y preguntad: ¿qué siente Linda? ¿Le apetece de verdad?</li>
<li>Dejad que coloreen como quieran. Linda puede ser parda clarita, rosa o de rayas.</li>
<li>Terminad con «El semáforo de las ganas»: es la mejor forma de ensayar.</li>
</ol>
<p>En cada escena se esconde Mica, la hormiga. ¡Buscadla! Al final hay 20 páginas de pasatiempos, impresas por las dos caras: usad lápices o rotuladores finos.</p>
</div>''')


def pagina_guia2():
    return pag(f'''<div class="note">
<h2>Frases y preguntas</h2>
<h3>Frases que ayudan</h3>
<ul>
<li>Si siempre dice que sí: «¿Te apetece de verdad o lo dices para que nadie se enfade?».</li>
<li>Para ensayar un no: «Hoy no puedo, pero mañana sí» o «Ahora no, gracias».</li>
<li>Si le dicen que no: «Gracias por decírmelo».</li>
<li>Si se siente culpable: «Decir que no no te hace mala amiga».</li>
</ul>
<h3>Preguntas para conversar</h3>
<ul>
<li>¿Por qué decía Linda que sí a todo? ¿Cómo se sentía?</li>
<li>¿Qué le dijo Hera? ¿Qué hizo Lúa para ayudarla?</li>
<li>¿Cómo reaccionó Raspi cuando Linda le dijo que no por primera vez?</li>
<li>¿Hay algo a lo que te cuesta decir que no? ¿Y algo que pides sin preguntar?</li>
<li>¿A quién le dirías «gracias por decírmelo»?</li>
</ul>
<h3>Cuándo buscar ayuda</h3>
<p>Este libro es un apoyo para conversar en casa, no un tratamiento. Si tu hijo lleva semanas triste o muy retraído, evita ir al colegio o sufre burlas o agresiones repetidas, habla con su tutor o tutora y con su pediatra o un psicólogo infantil.</p>
<p style="font-size:11.5pt">Lo que cuentan las golondrinas es cierto: cada primavera vuelven a nuestras tierras después de pasar el invierno en África.</p>
<div class="legal">© {ANIO} {AUTOR}. Todos los derechos reservados. Prohibida la reproducción total o parcial de esta obra sin permiso del autor. Primera edición. {VOLUMEN} de la serie «Lúa».</div>
</div>''')


def pagina_personajes():
    s = f'<text x="375" y="52" {font(44, 700)} fill="#111">Conoce a los amigos</text>'
    s += linda(130, 330, 0.55, 'happy') + csit(375, 330, 0.55, mood='happy') + hera_sit(620, 335, 0.58, 'smile')
    s += csit(250, 655, 0.58, mood='mischief', kind='raspi') + csit(500, 655, 0.58, mood='silly', kind='neu')
    for n, d, x, y in (('Linda', 'la que sale a saludar', 130, 378), ('Lúa', 'la gatita gris', 375, 378), ('Hera', 'la labradora sabia', 620, 378),
                       ('Raspi', 'la gata parda', 250, 703), ('Neu', 'la gata blanca', 500, 703)):
        s += f'<text x="{x}" y="{y}" {font(34, 700)} fill="#111">{n}</text><text x="{x}" y="{y + 28}" {font(19, 600)} fill="#111">{d}</text>'
    return pag(f'<div class="art">{svg(s, "0 0 750 760")}</div>'
               f'<div class="txt"><p style="font-size:14pt">Y Nuez, Pipa, Robin y las golondrinas. Mica, la hormiga, se esconde en cada escena. ¡Buscadla!</p></div>')


def pagina_escena(i):
    return pag(f'<div class="art">{svg(SCENES[i]() + hormiga(HIDDEN[i][0], HIDDEN[i][1], 1.0), "0 0 750 780", marco=True)}</div><div class="txt">{PAW}<p>{TEXTOS[i]}</p></div>')


# ------------------------------------------------------------- actividades
def pagina_semaforo():
    s = f'<text x="375" y="46" {font(34, 700)} fill="#111">El semáforo de las ganas</text>'
    s += f'<rect x="40" y="90" width="170" height="440" rx="40" fill="#fff" {ST}/>'
    for i in range(3):
        s += f'<circle cx="125" cy="{170 + i * 130}" r="46" fill="#fff" {ST}/>'
    for i, t in enumerate(('Me apetece', 'No estoy seguro', 'No quiero')):
        y = 90 + i * 150
        s += f'<rect x="250" y="{y}" width="460" height="108" rx="22" fill="#fff" {ST} stroke-dasharray="2 12"/>'
        s += f'<text x="480" y="{y + 134}" {font(22, 700)} fill="#111">{t}</text>'
    return pag(f'<div class="art">{svg(s, "0 0 750 560")}</div>'
               f'<div class="note"><p style="font-size:14pt;text-align:center"><b>Colorea el semáforo y dibuja en cada cuadro algo que sientes así.</b></p>'
               f'<p style="font-family:Fraunces;font-weight:600;font-size:16pt;margin-top:.12in">Algo a lo que me cuesta decir que no:</p>'
               f'<div class="line"></div><div class="line"></div></div>')


def pagina_aprendizaje():
    filas = [('linda', 'happy', 'Linda aprendió que decir que no con cariño no es ser mala.'),
             ('lua', 'happy', 'Lúa aprendió a preguntar sin sermonear.'),
             ('raspi', 'mischief', 'Raspi aprendió a preguntar si el otro puede antes de pedir.'),
             ('neu', 'silly', 'Neu aprendió que un no no es un portazo.'),
             ('hera', 'smile', 'Hera nos recordó que cuidarse permite cuidar a los demás.')]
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


def pagina_frases():
    s = f'<text x="375" y="46" {font(32, 700)} fill="#111">Cómo decir que no con cariño</text>'
    frases = ['Hoy no puedo,|pero mañana sí', 'Ahora no,|gracias', 'Prefiero no|hacerlo', 'Ahora tengo|mis cosas']
    for i, t in enumerate(frases):
        x = 25 + (i % 2) * 365
        y = 90 + (i // 2) * 210
        s += bubble(x, y, 335, 120, t, x + 120, y + 190, 30)
    s += linda(110, 640, 0.35, 'smile') + csit(640, 640, 0.35, mood='happy')
    s += f'<text x="375" y="560" {font(26, 700)} fill="#111">Y tú, ¿cómo lo dirías?</text>'
    return pag(f'<div class="art">{svg(s, "0 0 750 660")}</div>'
               f'<div class="txt" style="text-align:left"><div class="line"></div><div class="line"></div></div>')


def pagina_tiempo():
    s = f'<text x="375" y="46" {font(34, 700)} fill="#111">Mi tiempo</text>'
    s += f'<circle cx="375" cy="320" r="230" fill="#fff" {ST}/><path d="M375,90 L375,550 M145,320 L605,320" fill="none" {ST}/>'
    for x, y, t in ((260, 220, 'Para los demás'), (490, 220, 'Para mí'), (260, 430, 'Para descansar'), (490, 430, 'Para jugar')):
        s += f'<text x="{x}" y="{y}" {font(22, 700)} fill="#111">{t}</text>'
    s += reloj(90, 90, 40, 3, 0) + reloj(660, 90, 40, 9, 0)
    return pag(f'<div class="art">{svg(s, "0 0 750 590")}</div>'
               f'<div class="txt" style="text-align:left"><p style="font-size:14pt;font-family:Nunito;font-weight:700">Colorea cada trozo del día según el tiempo que le das a cada cosa. ¿Hay un trozo demasiado pequeño?</p><div class="line"></div></div>')


def pagina_pedir():
    s = f'<text x="375" y="46" {font(34, 700)} fill="#111">Pedir bien</text>'
    for i, t in enumerate(('Por favor', '¿Puedes?', 'Gracias', 'No pasa nada')):
        x = 25 + (i % 2) * 365
        y = 90 + (i // 2) * 200
        s += bubble(x, y, 335, 110, t, x + 120, y + 170, 34)
    s += csit(130, 650, 0.3, mood='happy', kind='raspi') + linda(620, 650, 0.3, 'smile')
    return pag(f'<div class="art">{svg(s, "0 0 750 660")}</div>'
               f'<div class="txt" style="text-align:left"><p style="font-size:14pt;font-family:Nunito;font-weight:700">Antes de pedir algo, pregunta si el otro puede. Y si te dicen que no, di «gracias por decírmelo». Escribe algo que vayas a pedir esta semana:</p><div class="line"></div></div>')


def pagina_diploma():
    s = f'<rect x="20" y="20" width="710" height="660" rx="30" fill="none" {ST} stroke-width="8"/>'
    s += f'<rect x="42" y="42" width="666" height="616" rx="20" fill="none" {ST} stroke-dasharray="3 12"/>'
    s += star(95, 100, 24) + star(655, 100, 24)
    s += outlined_text(375, 150, 'DIPLOMA', 80)
    s += f'<text x="375" y="198" {font(22, 600)} fill="#111">de amigo o amiga que sabe decir sí y no</text>'
    s += f'<path d="M150,290 L600,290" {ST} stroke-width="4"/><text x="375" y="325" {font(21, 600)} fill="#111">(escribe aquí tu nombre)</text>'
    prom = ['Diré que sí cuando me apetezca de verdad.', 'Diré que no con cariño cuando lo necesite.', 'Preguntaré antes de pedir y aceptaré un no.']
    for i, p in enumerate(prom):
        s += star(100, 392 + i * 50, 13) + f'<text x="130" y="{399 + i * 50}" {font(23, 600, "start")} fill="#111">{p}</text>'
    s += f'<g transform="translate(140,575) scale(.3)">{cat_head(.3, "joy", 0, False, "linda")}</g><g transform="translate(610,575) scale(.3)">{cat_head(.3, "happy")}</g>'
    s += f'<path d="M230,610 L370,610 M390,610 L530,610" {ST} stroke-width="4"/><text x="300" y="640" {font(18, 600)} fill="#111">Mi firma</text><text x="460" y="640" {font(18, 600)} fill="#111">Un adulto que me quiere</text>'
    return pag(f'<div style="margin-top:.35in">{svg(s, "0 0 750 700")}</div>')


def pasatiempos():
    P.ADIV[1] = ('Vuelvo cada primavera de muy lejos y hago mi nido bajo el tejado. Soy negra y blanca y vuelo muy rápido.', 'La golondrina')
    P.ADIV[4] = ('Soy una palabra muy corta y a veces cuesta decirme. Si me dices con cariño, cuidas de ti y de los demás.', 'El no')
    P.LIKE['flor'] = lambda x, y: flower(x, y + 10, 1.1)
    cast = [dict(name='Lúa', fig=lambda cx, g, s: csit(cx, g, s, mood='happy'), h=402, like='pez'),
            dict(name='Linda', fig=lambda cx, g, s: linda(cx, g, s, 'happy'), h=402, like='flor'),
            dict(name='Hera', fig=lambda cx, g, s: hera_sit(cx, g, s, 'smile'), h=335, like='hueso'),
            dict(name='Nuez', fig=lambda cx, g, s: squirrel(cx, g, s, 'happy'), h=300, like='bellota')]
    sombra_cast = [dict(name='Linda', fig=lambda cx, g, s: linda(cx, g, s, 'happy'), h=402),
                   dict(name='Hera', fig=lambda cx, g, s: hera_sit(cx, g, s, 'smile'), h=335),
                   dict(name='Nuez', fig=lambda cx, g, s: squirrel(cx, g, s, 'happy'), h=300),
                   dict(name='Pipa', fig=lambda cx, g, s: bird(cx, g, s, 'happy'), h=150)]
    cfg = dict(cast=cast, sombra_cast=sombra_cast, hat_name='Linda', words=['LUA', 'LINDA', 'HERA', 'RASPI', 'NEU', 'GRACIAS', 'ABRAZO', 'AMIGOS'],
               head_main=lambda cx, cy, s, mood: f'<g transform="translate({cx},{cy}) scale({s})">{cat_head(s, mood)}</g>',
               head_hat=lambda cx, cy, s: f'<g transform="translate({cx},{cy}) scale({s})">{cat_head(s, "happy", 0, False, "linda")}</g>',
               hero_sit=lambda cx, g, s, mood: csit(cx, g, s, mood=mood),
               story=[SCENES[0], SCENES[4], SCENES[10], SCENES[17]],
               retos=['Di que sí a algo que de verdad te apetezca.', 'Practica un no con cariño delante del espejo.', 'Pide algo con «por favor» y da las gracias.',
                      'Pregunta «¿puedes?» antes de pedir un favor.', 'Si te dicen que no, responde «no pasa nada».', 'Saluda a alguien nuevo con una sonrisa.',
                      'Dibuja algo para alguien que cumple años.', 'Descansa diez minutos sin pantallas.', 'Cuenta a un adulto algo que no te gustó.',
                      'Da un abrazo a quien tú quieras, si te apetece.'],
               extra=dict(bee=bee, snail=snail, tin_can=tin_can, rocks=rocks, sprout=sprout, leaf=leaf))
    out = P.build(cfg, TITULO)
    rep = {'Mandala del jardín': 'Mandala de primavera', 'Diez retos de jardín': 'Diez retos de sí y no',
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
    p += [pagina_semaforo(), BLANCO, pagina_aprendizaje(), BLANCO, pagina_frases(), BLANCO, pagina_tiempo(), BLANCO,
          pagina_pedir(), BLANCO, pagina_diploma(), BLANCO] + pasatiempos()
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


CONTRA = ['Volumen VI de la serie Lúa', 'Linda sale a saludar a todo el que llega y no', 'sabe decir que no. Hasta que un día está tan',
          'cansada que no puede recibir a las golondrinas.', 'Un cuento sobre ser muy buena y aprender a', 'decir que no con cariño, sin dejar de querer',
          'a nadie.', 'Con guía para familias.']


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
    s += f'<rect x="{sx}" y="0" width="{sw}" height="{Hu}" fill="#c9a06a"/>'
    halo = f'stroke="{crema}" stroke-width="10" stroke-opacity=".85" paint-order="stroke" stroke-linejoin="round"'
    s += f'<text x="{cx0}" y="120" font-family="Fraunces" font-weight="700" font-size="30" fill="{tinta}" {halo} text-anchor="middle" letter-spacing="9">VOLUMEN VI</text>'
    s += f'<text x="{cx0}" y="222" font-family="Fraunces" font-weight="700" font-size="96" fill="{tinta}" {halo} text-anchor="middle">Lúa y</text>'
    s += f'<text x="{cx0}" y="318" font-family="Fraunces" font-weight="700" font-size="96" fill="#a9672e" {halo} text-anchor="middle">Linda</text>'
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
