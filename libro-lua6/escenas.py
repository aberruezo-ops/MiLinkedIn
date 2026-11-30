# Libro 6: "Lúa y Linda, la que decía que sí". Lienzo de cada escena: 750 x 780.
from erizo import *

W, H = 750, 780


def csit(cx, g, s=1.0, **kw):
    return cat_sit(cx, g - 272 * s, s, **kw)


def linda(cx, g, s=0.85, mood='happy', **kw):
    return csit(cx, g, s, mood=mood, kind='linda', **kw)


def robin(cx, g, s=0.45, mood='smile', **kw):
    return csit(cx, g, s, mood=mood, kind='robin', **kw)


def tufts(pts):
    return ''.join(grass(x, y, k) for x, y, k in pts)


def flowers(pts):
    return ''.join(flower(x, y, k) for x, y, k in pts)


def paw(x, y, k=1.0, ang=0):
    s = f'<g transform="translate({x},{y}) rotate({ang}) scale({k})"><ellipse cx="0" cy="8" rx="13" ry="10" fill="#fff" {ST} stroke-width="3"/>'
    for dx, dy in ((-16, -8), (-6, -17), (6, -17), (16, -8)):
        s += f'<ellipse cx="{dx}" cy="{dy}" rx="5" ry="6.5" fill="#fff" {ST} stroke-width="3"/>'
    return s + '</g>'


def acorn(x, y, k=1.0, ang=0):
    s = f'<g transform="translate({x},{y}) rotate({ang}) scale({k})">'
    s += f'<ellipse cx="0" cy="6" rx="15" ry="19" fill="#fff" {ST} stroke-width="3.4"/>'
    s += f'<path d="M-18,-4 Q0,-26 18,-4 Z" fill="#fff" {ST} stroke-width="3.4"/><path d="M0,-18 L2,-28" fill="none" {ST} stroke-width="3.4"/>'
    return s + '</g>'


def hormiga(x, y, k=1.0):
    """Mica, la hormiga escondida."""
    s = f'<g transform="translate({x},{y}) scale({k})">'
    s += f'<ellipse cx="-18" cy="0" rx="14" ry="10" fill="#fff" {ST} stroke-width="3"/><ellipse cx="0" cy="0" rx="9" ry="8" fill="#fff" {ST} stroke-width="3"/><circle cx="14" cy="-2" r="8" fill="#fff" {ST} stroke-width="3"/>'
    for dx in (-4, 2, 8):
        s += f'<path d="M{dx},6 L{dx - 5},16 M{dx},-4 L{dx - 4},-14" fill="none" {ST} stroke-width="2.6"/>'
    s += f'<path d="M18,-8 Q26,-18 30,-14" fill="none" {ST} stroke-width="2.6"/>'
    return s + '</g>'


def verja(x0, x1, g, h=150, hueco=None):
    """Verja del jardin con una puerta abierta opcional (hueco = x centro)."""
    s = ''
    x = x0
    while x < x1:
        if hueco is not None and abs(x - hueco) < 50:
            x += 36
            continue
        s += f'<path d="M{x},{g} L{x},{g - h} L{x + 9},{g - h - 14} L{x + 18},{g - h} L{x + 18},{g} Z" fill="#fff" {ST} stroke-width="3.4"/>'
        x += 30
    s += f'<path d="M{x0},{g - h * .75} L{x1},{g - h * .75} M{x0},{g - h * .3} L{x1},{g - h * .3}" fill="none" {ST} stroke-width="4"/>'
    if hueco is not None:
        s += f'<path d="M{hueco - 52},{g} L{hueco - 52},{g - h - 30} Q{hueco},{g - h - 80} {hueco + 52},{g - h - 30} L{hueco + 52},{g}" fill="none" {ST} stroke-width="5"/>'
    return s


def cojin(x, g, w=150):
    return f'<path d="M{x - w / 2},{g} Q{x - w / 2 - 8},{g - 38} {x},{g - 36} Q{x + w / 2 + 8},{g - 38} {x + w / 2},{g} Z" fill="#fff" {ST}/><circle cx="{x}" cy="{g - 38}" r="5" fill="#fff" {ST} stroke-width="3"/>'


def saco(x, g, k=1.0):
    s = f'<path d="M{x - 55 * k},{g} Q{x - 75 * k},{g - 80 * k} {x - 30 * k},{g - 120 * k} L{x + 30 * k},{g - 120 * k} Q{x + 75 * k},{g - 80 * k} {x + 55 * k},{g} Z" fill="#fff" {ST}/>'
    s += f'<path d="M{x - 30 * k},{g - 120 * k} Q{x},{g - 100 * k} {x + 30 * k},{g - 120 * k}" fill="none" {ST} stroke-width="3.4"/>'
    s += f'<path d="M{x - 26 * k},{g - 120 * k} L{x - 34 * k},{g - 140 * k} M{x + 26 * k},{g - 120 * k} L{x + 34 * k},{g - 140 * k}" fill="none" {ST} stroke-width="4"/>'
    s += acorn(x - 14 * k, g - 50 * k, 0.9 * k) + acorn(x + 18 * k, g - 36 * k, 0.8 * k, 20)
    return s


def reloj(x, y, r=60, h=10, m=0):
    s = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" {ST}/>'
    for a in range(0, 360, 30):
        t = math.radians(a - 90)
        s += f'<path d="M{x + math.cos(t) * r * .82:.0f},{y + math.sin(t) * r * .82:.0f} L{x + math.cos(t) * r * .92:.0f},{y + math.sin(t) * r * .92:.0f}" fill="none" {ST} stroke-width="3"/>'
    ah = math.radians((h % 12) * 30 + m * .5 - 90)
    am = math.radians(m * 6 - 90)
    s += f'<path d="M{x},{y} L{x + math.cos(ah) * r * .5:.0f},{y + math.sin(ah) * r * .5:.0f}" fill="none" {ST} stroke-width="5"/>'
    s += f'<path d="M{x},{y} L{x + math.cos(am) * r * .75:.0f},{y + math.sin(am) * r * .75:.0f}" fill="none" {ST} stroke-width="3.4"/>'
    return s


def charco(x, g, w=200):
    return f'<ellipse cx="{x}" cy="{g}" rx="{w / 2}" ry="{w / 8}" fill="#fff" {ST}/><path d="M{x - w * .3},{g} q{w * .1},-6 {w * .2},0 t{w * .2},0" fill="none" {ST} stroke-width="3"/>'


def tarta(x, g, k=1.0):
    s = f'<rect x="{x - 90 * k}" y="{g - 50 * k}" width="{180 * k}" height="{50 * k}" rx="8" fill="#fff" {ST}/>'
    s += f'<rect x="{x - 65 * k}" y="{g - 95 * k}" width="{130 * k}" height="{45 * k}" rx="8" fill="#fff" {ST}/>'
    s += f'<path d="M{x - 90 * k},{g - 36 * k} q{18 * k},{14 * k} {36 * k},0 t{36 * k},0 t{36 * k},0 t{36 * k},0 t{36 * k},0" fill="none" {ST} stroke-width="3"/>'
    for dx in (-40, -13, 14, 41):
        s += f'<path d="M{x + dx * k},{g - 95 * k} L{x + dx * k},{g - 120 * k}" fill="none" {ST} stroke-width="4"/>'
        s += f'<path d="M{x + dx * k},{g - 124 * k} q-7,-12 0,-20 q7,10 0,20 Z" fill="#fff" {ST} stroke-width="2.6"/>'
    return s


def golondrina(x, y, k=1.0, flip=1):
    """Golondrina en vuelo: cuerpo, alas en arco y cola en horquilla."""
    s = f'<g transform="translate({x},{y}) scale({flip * k},{k})">'
    s += f'<path d="M-30,0 Q-10,-24 10,-4 Q20,-18 40,-24 Q28,-4 16,6 Q-6,14 -30,0 Z" fill="#fff" {ST} stroke-width="3.4"/>'
    s += f'<path d="M-30,0 L-52,-8 M-30,0 L-54,10" fill="none" {ST} stroke-width="3.4"/>'
    s += f'<circle cx="14" cy="-2" r="2.6" fill="#111"/>'
    return s + '</g>'


def cable(x0, x1, y):
    return f'<path d="M{x0},{y} Q{(x0 + x1) / 2},{y + 22} {x1},{y}" fill="none" {ST} stroke-width="4"/>'


def papel(x, y, w=170, h=210, flor=True):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fff" {ST}/>'
    if flor:
        s += flower(x + w / 2, y + h * .62, 0.9)
    return s


# --------------------------------------------------------------------- escenas
def e1():
    s = sun(120, 120, 40) + cloud(480, 60, 160) + hill(705, W, H, 15)
    s += verja(10, 740, 640, 130, hueco=480)
    s += linda(250, 726, 0.95, 'smile', wave=False, look=1)
    s += flowers([(60, 765, 0.9), (360, 770, 0.8), (700, 768, 0.9)]) + tufts([(160, 770, 1.3), (560, 774, 1.2)])
    return s


def e2():
    s = sun(660, 85, 36) + cloud(40, 50, 140) + hill(705, W, H, 15)
    s += linda(260, 726, 0.9, 'joy', wave=True)
    s += bird(520, 460, 0.9, 'happy') + squirrel(620, 740, 0.7, 'happy') + butterfly(120, 360, 0.6) + butterfly(470, 300, 0.5)
    s += bubble(20, 80, 300, 90, '¡Bienvenidos!', 200, 330, 34)
    s += heart(400, 300, 0.32) + flowers([(60, 768, 0.9), (400, 772, 0.8)]) + tufts([(700, 774, 1.2)])
    return s


def e3():
    s = sun(90, 85, 34) + cloud(480, 50, 150) + hill(705, W, H, 15)
    s += csit(120, 725, 0.8, mood='mischief', kind='raspi', look=1)
    s += linda(450, 726, 0.9, 'happy')
    s += cojin(450, 450, 150)
    s += bubble(20, 100, 300, 100, '¿Me llevas|mi cojín?', 150, 360, 28)
    s += bubble(420, 60, 200, 80, '¡Sí!', 480, 360, 40)
    s += tufts([(300, 774, 1.3), (700, 774, 1.2)])
    return s


def e4():
    s = hill(705, W, H, 15) + cloud(40, 50, 140) + sun(660, 85, 34)
    s += csit(500, 728, 0.7, mood='silly', kind='neu', tail='up', look=-1)
    s += linda(180, 726, 0.9, 'worried', look=1)
    s += bubble(300, 90, 400, 100, '¿Me haces de público|para mi función?', 520, 360, 24)
    s += bubble(20, 100, 200, 80, '¡Sí!', 150, 350, 38)
    s += star(420, 560, 14) + star(640, 520, 12)
    return s


def e5():
    s = sun(90, 85, 34) + cloud(480, 50, 150) + hill(705, W, H, 15)
    s += linda(220, 726, 0.85, 'worried', look=-1)
    s += saco(470, 735, 1.3)
    s += squirrel(660, 745, 0.8, 'happy')
    s += bubble(400, 90, 330, 100, '¿Puedes cargar|mis bellotas?', 650, 520, 26)
    s += bubble(20, 100, 200, 80, '¡Sí!', 170, 400, 38)
    s += acorn(330, 760, 1.0) + tufts([(60, 774, 1.3)])
    return s


def e6():
    s = hill(705, W, H, 15) + tree(560, 725, 1.1) + cloud(40, 50, 140)
    s += bird(570, 300, 0.7, 'worried') + f'<path d="M500,330 Q560,370 620,330" fill="none" {ST} stroke-width="4"/>'
    s += linda(220, 726, 0.9, 'worried', look=1)
    s += thought(30, 60, 330, 190, [(150, 270, 12), (160, 305, 8)])
    s += cojin(100, 200, 70) + saco(200, 225, 0.55) + acorn(290, 190, 0.9)
    return s


def e7():
    s = hill(705, W, H, 15) + sun(660, 85, 36) + cloud(40, 50, 140)
    s += papel(430, 360, 200, 250, flor=False) + f'<path d="M530,520 L530,470 M530,470 Q515,450 530,430 Q545,450 530,470" fill="none" {ST} stroke-width="3" stroke-dasharray="4 6"/>'
    s += linda(180, 726, 0.9, 'worried', look=1)
    s += reloj(560, 220, 70, 3, 40)
    s += bubble(20, 80, 320, 100, 'Es para Hera,|que cumple años', 140, 380, 24)
    s += tufts([(60, 774, 1.3), (700, 774, 1.2)])
    return s


def e8():
    s = hill(705, W, H, 15) + cloud(480, 50, 150)
    s += linda(280, 726, 0.95, 'sad', tail='down')
    s += f'<path d="M250,470 q10,16 0,24" fill="none" {ST} stroke-width="3.4"/>'
    s += csit(600, 726, 0.6, mood='worried', look=-1)
    s += bubble(400, 90, 320, 100, 'Linda está cansada|y no lo dice', 600, 440, 24)
    s += tufts([(60, 774, 1.3)])
    return s


def e9():
    s = hill(705, W, H, 15) + cloud(40, 50, 140) + sun(660, 85, 34)
    s += linda(190, 726, 0.9, 'sad', tail='down', look=1) + csit(430, 726, 0.85, mood='smile', look=-1)
    s += bubble(300, 50, 420, 110, '¿Cuántas veces has|dicho que sí hoy?', 440, 400, 26)
    s += tufts([(60, 774, 1.3), (640, 774, 1.2)]) + flowers([(700, 770, 0.8)])
    return s


def e10():
    s = hill(705, W, H, 15) + cloud(480, 50, 150)
    s += linda(190, 726, 0.9, 'sad', tail='down', look=1) + csit(430, 726, 0.85, mood='worried', look=-1)
    s += bubble(300, 60, 420, 110, '¿Y cuántas querías|decir que no?', 440, 400, 26)
    s += bubble(20, 110, 220, 80, 'Casi todas...', 150, 410, 26)
    s += tufts([(660, 774, 1.3)])
    return s


def e11():
    s = cloud(40, 50, 140) + hill(705, W, H, 15)
    for x, y, k, f in ((140, 170, 1.0, 1), (260, 120, 0.9, 1), (380, 190, 1.0, 1), (500, 130, 0.9, 1), (610, 200, 1.0, 1)):
        s += golondrina(x, y, k, f)
    s += linda(230, 726, 0.9, 'sad', tail='down', look=-1)
    s += bird(620, 735, 0.9, 'open') + bubble(380, 330, 340, 100, '¡Llegan las golondrinas!', 620, 560, 24)
    s += f'<text x="370" y="620" {font(36, 700)} fill="#111">zzz...</text>'
    return s


def e12():
    s = hill(705, W, H, 15) + sun(90, 85, 34) + cloud(480, 50, 150)
    s += hera_sit(480, 728, 1.0, 'smile') + linda(150, 726, 0.8, 'sad', look=1)
    s += bubble(30, 60, 440, 130, 'Decir no con cariño|no es ser mala', 480, 330, 28)
    s += heart(300, 300, 0.32) + tufts([(60, 774, 1.3), (330, 774, 1.2)])
    return s


def e13():
    s = hill(705, W, H, 15) + cloud(40, 50, 140) + sun(660, 85, 34)
    s += charco(190, 740, 260) + linda(190, 705, 0.75, 'smile', look=1)
    s += csit(560, 726, 0.8, mood='mischief', kind='raspi', look=-1)
    s += bubble(20, 60, 400, 110, 'Hoy no puedo,|pero mañana sí', 200, 380, 26)
    s += tufts([(360, 774, 1.2), (700, 774, 1.2)])
    return s


def e14():
    s = hill(705, W, H, 15) + cloud(40, 50, 140) + sun(660, 85, 34)
    s += linda(180, 726, 0.9, 'smile') + csit(540, 726, 0.8, mood='open', kind='raspi', look=-1)
    s += cojin(540, 770, 130)
    s += bubble(20, 60, 340, 110, 'Hoy no puedo llevarte|el cojín, pero mañana sí', 190, 400, 20)
    s += bubble(400, 80, 300, 90, 'Vale, lo llevo yo', 550, 400, 26)
    return s


def e15():
    s = hill(705, W, H, 15) + cloud(480, 50, 150) + sun(90, 85, 34)
    s += linda(170, 726, 0.9, 'smile', look=1) + csit(520, 728, 0.7, mood='silly', kind='neu', tail='up')
    s += bubble(20, 80, 360, 110, 'Ahora no, pero mañana|vengo a verte', 180, 400, 22)
    s += bubble(400, 100, 320, 100, '¡Mañana será|aún mejor!', 540, 460, 26)
    s += star(660, 360, 14) + heart(380, 350, 0.3) + tufts([(60, 774, 1.3)])
    return s


def e16():
    s = hill(705, W, H, 15) + cloud(40, 50, 140) + sun(660, 85, 34)
    s += linda(150, 726, 0.8, 'joy') + squirrel(350, 740, 0.8, 'happy') + bird(540, 500, 0.9, 'happy') + csit(680, 728, 0.5, mood='happy')
    s += bubble(230, 50, 240, 80, 'Por favor...', 330, 520, 28)
    s += bubble(500, 150, 240, 100, 'Gracias por|decírmelo', 560, 440, 20)
    s += heart(180, 360, 0.3) + tufts([(450, 776, 1.2)])
    return s


def e17():
    s = hill(705, W, H, 15) + tree(620, 725, 1.0) + cloud(40, 50, 140) + sun(660, 85, 30)
    s += linda(260, 726, 0.95, 'joy')
    s += papel(380, 560, 160, 190, True) + f'<path d="M370,720 L430,700" fill="none" {ST} stroke-width="6"/>'
    s += flowers([(60, 768, 0.9), (150, 772, 0.8)]) + tufts([(540, 776, 1.2)])
    return s


def e18():
    s = hill(705, W, H, 15) + cloud(40, 50, 140) + luces_banner()
    s += hera_sit(610, 728, 0.7, 'joy') + linda(130, 726, 0.75, 'joy', wave=True)
    s += tarta(375, 740, 1.0)
    s += papel(460, 560, 80, 100, True)
    s += bubble(20, 180, 330, 90, '¡Feliz cumpleaños!', 130, 500, 28)
    return s


def luces_banner():
    s = f'<path d="M20,60 Q375,140 730,60" fill="none" {ST} stroke-width="3"/>'
    for i in range(10):
        t = i / 9
        x = 20 + 710 * t
        y = 60 + 80 * t * (1 - t) * 2 * .5 * 2 * .5 * 2
        s += f'<path d="M{x - 18:.0f},{y:.0f} L{x + 18:.0f},{y:.0f} L{x:.0f},{y + 38:.0f} Z" fill="#fff" {ST} stroke-width="3.2"/>'
    return s


def e19():
    s = sun(660, 85, 36) + hill(705, W, H, 15)
    s += verja(10, 740, 640, 130, hueco=480)
    for x, y, k in ((300, 130, 1.1), (440, 90, 1.0), (560, 170, 1.1), (200, 220, 0.9), (650, 260, 0.9)):
        s += golondrina(x, y, k, -1 if x < 400 else 1)
    s += linda(260, 726, 0.95, 'joy', wave=True)
    s += bubble(380, 330, 300, 90, '¡Bienvenidas!', 330, 520, 32)
    s += flowers([(60, 768, 0.9), (400, 772, 0.8)])
    return s


def e20():
    s = cloud(40, 50, 140) + hill(705, W, H, 15) + cable(0, 750, 190)
    for x in (120, 220, 330, 440, 540, 640):
        s += bird(x, 200, 0.45, 'happy')
    s += linda(170, 726, 0.8, 'happy') + csit(330, 728, 0.75, mood='happy') + hera_sit(520, 730, 0.7, 'smile') + csit(660, 728, 0.45, mood='silly', kind='neu')
    s += bubble(260, 250, 440, 100, 'Venimos de África,|¡de muy lejos!', 520, 440, 24)
    return s


def e21():
    s = moon(620, 110, 60) + star(100, 90, 16) + star(250, 150, 12) + twinkle(400, 80, 1.0) + star(520, 230, 12)
    s += hill(705, W, H, 20)
    s += linda(240, 726, 0.9, 'joy') + csit(460, 726, 0.85, mood='happy')
    s += bubble(40, 190, 290, 100, 'Dije que sí|diez veces', 220, 400, 24)
    s += bubble(400, 210, 310, 100, 'Y que no cuatro.|Y me siento mejor', 500, 400, 22)
    s += heart(375, 220, 0.34)
    return s


SCENES = [e1, e2, e3, e4, e5, e6, e7, e8, e9, e10, e11, e12, e13, e14, e15, e16, e17, e18, e19, e20, e21]

# Mica, la hormiga escondida (indice de escena: x, y). La hormiga ya es pequeña: va en el suelo o en un borde.
HIDDEN = {0: (80, 748), 1: (700, 330), 2: (70, 600), 3: (330, 770), 4: (690, 760), 5: (90, 620), 6: (90, 600), 7: (70, 640),
          8: (330, 770), 9: (80, 650), 10: (80, 400), 11: (330, 750), 12: (640, 640), 13: (320, 770), 14: (320, 760), 15: (80, 630),
          16: (80, 640), 17: (40, 460), 18: (80, 640), 19: (80, 400), 20: (80, 640)}

TEXTOS = [
    "Todas las mañanas, antes de que saliera el sol, Linda ya estaba en la verja del jardín, por si llegaba alguien. Linda era una gatita parda, pero tan clarita que parecía un café con mucha leche.",
    "A Linda le encantaba recibir. Saludaba a Pipa, a Nuez, a las mariposas y hasta a las moscas despistadas. «¡Bienvenidos!», decía con la patita en alto. Todo el mundo la quería.",
    "Pero Linda tenía un problema: no sabía decir que no. Raspi le dijo: «¿Me llevas mi cojín hasta el cobertizo?». «¡Sí!», respondió Linda. Y fue, aunque tenía otra cosa que hacer.",
    "Luego Neu le pidió: «¿Me haces de público para mi función?». «¡Sí!», dijo Linda. Y se pasó una hora entera sentada, con ganas de estar en otro sitio.",
    "Después Nuez le dijo: «¿Puedes cargar mis bellotas?». «¡Sí!», contestó Linda, y arrastró un saco más grande que ella. Cada vez que decía que sí, le pesaba un poquito más el corazón.",
    "Pipa le pidió que vigilara su nido. Y así, entre cojines, bellotas, funciones y nidos, a Linda ya no le cabía nada más en el día. Pero seguía sonriendo.",
    "Linda tenía un plan para esa tarde: terminar el dibujo de una flor para Hera, que cumplía años. Pero miró el reloj y se dio cuenta de que no le quedaba tiempo ni para empezar.",
    "Se sentó sola, con una sonrisa que ya no era de verdad. Estaba cansadísima, pero no se lo dijo a nadie. Linda siempre había pensado que ser buena era decir que sí a todo.",
    "Lúa la vio desde lejos y se sentó a su lado. «¿Cuántas veces has dicho que sí hoy?». Linda contó con las patas y se le acabaron los dedos. «Muchas», susurró.",
    "«¿Y cuántas veces has dicho que sí cuando querías decir que no?». Linda se quedó callada un buen rato. «Casi todas», confesó con un hilito de voz.",
    "De pronto se oyó un aleteo enorme. Eran las golondrinas, que volvían de un viaje larguísimo. ¡Había que recibirlas! Pero Linda estaba tan agotada que no pudo ni levantarse. Por primera vez, no salió a saludar.",
    "Hera se acercó despacio. «Se puede ser muy buena y decir que no», le dijo. «Decir que no con cariño no es ser mala. Es cuidarte para poder cuidar a los demás».",
    "«¿Y cómo se dice?», preguntó Linda. «Prueba con: “Hoy no puedo, pero mañana sí”». Linda lo ensayó delante de un charco, primero muy bajito y luego más fuerte.",
    "Se lo dijo a Raspi: «Hoy no puedo llevarte el cojín, pero mañana sí». Raspi pestañeó, sorprendida. «Vale», dijo. «Lo llevo yo. Perdona, no te pregunté si podías».",
    "A Neu le dijo: «Ahora no puedo ser tu público, pero mañana voy a verte». Neu sonrió: «¡Mañana será aún mejor!». Y se puso a ensayar con más ganas.",
    "Nuez y Pipa también entendieron. Se dieron cuenta de que llevaban meses pidiéndole cosas sin preguntar si podía. Desde entonces pedían por favor, y daban las gracias, sobre todo cuando Linda decía que no.",
    "Linda terminó su dibujo con calma, sentada bajo el árbol, con todo el tiempo del mundo. Le salió la flor más bonita que había hecho jamás.",
    "Por la tarde, todos cantaron «cumpleaños feliz» a Hera. Linda le dio su flor. «Es el regalo más bonito», dijo Hera, «porque lo has hecho con tu tiempo y con tus ganas».",
    "Entonces Linda se acordó de las golondrinas. Salió a la verja, descansada y contenta, con la patita en alto. «¡Bienvenidas!». Esta vez era un sí de verdad.",
    "Las golondrinas contaron su viaje: habían cruzado el mar desde África. Linda las escuchó con los ojos muy abiertos. Un sí vale mucho más cuando se puede decir que no.",
    "Esa noche, bajo la luna, Linda le dijo a Lúa: «Hoy dije que sí diez veces y que no cuatro». Sonrió. «Y me siento mejor las dos veces».",
]
