# Libro 4: "Lúa y Robin, la más pequeña". Lienzo de cada escena: 750 x 780.
from erizo import *

W, H = 750, 780
R = 'robin'


def csit(cx, g, s=1.0, **kw):
    """Gata sentada apoyada en el suelo g."""
    return cat_sit(cx, g - 272 * s, s, **kw)


def robin(cx, g, s=0.45, mood='smile', **kw):
    return csit(cx, g, s, mood=mood, kind=R, **kw)


def tufts(pts):
    return ''.join(grass(x, y, k) for x, y, k in pts)


def flowers(pts):
    return ''.join(flower(x, y, k) for x, y, k in pts)


def acorn(x, y, k=1.0, ang=0):
    s = f'<g transform="translate({x},{y}) rotate({ang}) scale({k})">'
    s += f'<ellipse cx="0" cy="6" rx="15" ry="19" fill="#fff" {ST} stroke-width="3.4"/>'
    s += f'<path d="M-18,-4 Q0,-26 18,-4 Z" fill="#fff" {ST} stroke-width="3.4"/><path d="M0,-18 L2,-28" fill="none" {ST} stroke-width="3.4"/>'
    return s + '</g>'


def wall(x0, x1, g, h=110):
    s = f'<rect x="{x0}" y="{g - h}" width="{x1 - x0}" height="{h}" fill="#fff" {ST}/>'
    for r in range(3):
        y = g - h + r * h / 3
        s += f'<path d="M{x0},{y + h / 3:.0f} L{x1},{y + h / 3:.0f}" fill="none" {ST} stroke-width="3"/>'
        off = 0 if r % 2 == 0 else 35
        x = x0 + 70 + off
        while x < x1:
            s += f'<path d="M{x},{y:.0f} L{x},{y + h / 3:.0f}" fill="none" {ST} stroke-width="3"/>'
            x += 70
    return s


def cesta(x, g, k=1.0):
    s = f'<path d="M{x - 70 * k},{g - 60 * k} L{x - 55 * k},{g} L{x + 55 * k},{g} L{x + 70 * k},{g - 60 * k} Z" fill="#fff" {ST}/>'
    for dy in (-40, -20):
        s += f'<path d="M{x - 66 * k},{g + dy * k} L{x + 66 * k},{g + dy * k}" fill="none" {ST} stroke-width="3"/>'
    for dx in (-35, 0, 35):
        s += f'<path d="M{x + dx * k},{g - 60 * k} L{x + dx * .85 * k},{g}" fill="none" {ST} stroke-width="3"/>'
    s += f'<ellipse cx="{x}" cy="{g - 60 * k}" rx="{70 * k}" ry="{10 * k}" fill="#fff" {ST}/>'
    return s


def shed(x, g, k=1.0, crack=True):
    """Cobertizo de madera con una rendija estrecha en la base."""
    s = f'<rect x="{x - 150 * k}" y="{g - 190 * k}" width="{300 * k}" height="{190 * k}" fill="#fff" {ST}/>'
    s += f'<path d="M{x - 170 * k},{g - 190 * k} L{x},{g - 270 * k} L{x + 170 * k},{g - 190 * k} Z" fill="#fff" {ST}/>'
    for i in range(1, 6):
        s += f'<path d="M{x - 150 * k + i * 50 * k},{g - 190 * k} L{x - 150 * k + i * 50 * k},{g}" fill="none" {ST} stroke-width="3"/>'
    s += f'<rect x="{x - 60 * k}" y="{g - 150 * k}" width="{120 * k}" height="{70 * k}" fill="#fff" {ST}/><path d="M{x},{g - 150 * k} L{x},{g - 80 * k} M{x - 60 * k},{g - 115 * k} L{x + 60 * k},{g - 115 * k}" fill="none" {ST} stroke-width="3"/>'
    if crack:
        s += f'<path d="M{x + 70 * k},{g} L{x + 70 * k},{g - 26 * k} Q{x + 85 * k},{g - 40 * k} {x + 100 * k},{g - 26 * k} L{x + 100 * k},{g} Z" fill="#fff" {ST}/>'
    return s


def hilo(x0, y0, x1, y1, sag=30):
    return f'<path d="M{x0},{y0} Q{(x0 + x1) / 2},{max(y0, y1) + sag} {x1},{y1}" fill="none" {ST} stroke-width="4" stroke-dasharray="10 6"/>'


def eyes_dark(x, y, k=1.0):
    return f'<ellipse cx="{x - 18 * k}" cy="{y}" rx="{9 * k}" ry="{12 * k}" fill="#111"/><ellipse cx="{x + 18 * k}" cy="{y}" rx="{9 * k}" ry="{12 * k}" fill="#111"/><circle cx="{x - 14 * k}" cy="{y - 4 * k}" r="{3 * k}" fill="#fff"/><circle cx="{x + 22 * k}" cy="{y - 4 * k}" r="{3 * k}" fill="#fff"/>'


def cobweb(x, y, k=1.0):
    s = ''
    for a in range(0, 360, 45):
        r = math.radians(a)
        s += f'<path d="M{x},{y} L{x + math.cos(r) * 60 * k:.0f},{y + math.sin(r) * 60 * k:.0f}" fill="none" {ST} stroke-width="2.6"/>'
    for rr in (20, 40, 58):
        s += f'<circle cx="{x}" cy="{y}" r="{rr * k}" fill="none" {ST} stroke-width="2.6" stroke-dasharray="6 5"/>'
    return s


# --------------------------------------------------------------------- escenas
def e1():
    s = sun(90, 90, 36) + cloud(500, 50, 150) + hill(705, W, H, 15)
    s += wall(0, 380, 640, 110) + fence(400, 745, 640, 80)
    s += robin(205, 530, 0.5, 'happy', look=1)
    s += csit(580, 730, 0.78, mood='smile', look=-1)
    s += butterfly(350, 300, 0.6) + flowers([(60, 765, 0.9), (330, 770, 0.8)]) + tufts([(460, 770, 1.3)])
    return s


def e2():
    s = sun(660, 85, 34) + cloud(40, 50, 140) + hill(705, W, H, 15)
    s += robin(375, 735, 0.5, 'smile')
    s += csit(105, 725, 0.7, mood='happy') + csit(235, 725, 0.55, mood='silly', kind='neu') + hera_sit(560, 728, 0.7, 'smile') + csit(690, 725, 0.52, mood='mischief', kind='raspi')
    s += bubble(20, 110, 270, 90, '¡Qué monísima!', 220, 400, 30)
    s += heart(375, 380, 0.34) + star(470, 350, 12)
    s += tufts([(60, 770, 1.3), (420, 772, 1.2)])
    return s


def e3():
    s = sun(90, 90, 34) + cloud(480, 50, 150) + hill(705, W, H, 15)
    s += wall(430, 760, 690, 130)
    s += cesta(250, 735, 1.0)
    s += robin(250, 676, 0.42, 'happy', look=1)
    s += csit(580, 710, 0.7, mood='mischief', kind='raspi', look=-1)
    s += bubble(400, 120, 300, 90, '¿Te echo|una pata?', 560, 450, 28)
    s += bubble(40, 130, 240, 80, 'Yo sola', 230, 480, 34)
    s += tufts([(60, 765, 1.3), (420, 772, 1.2)])
    return s


def e4():
    s = sun(660, 85, 34) + cloud(40, 50, 140) + hill(705, W, H, 15)
    s += robin(200, 720, 0.6, 'smile')
    s += csit(560, 728, 0.85, mood='silly', kind='neu', look=-1)
    s += bubble(340, 110, 380, 100, '¿Y tus colmillos|de arriba?', 560, 420, 30)
    s += bubble(20, 100, 300, 120, 'No los tengo.|Nací así', 190, 430, 30)
    s += tufts([(40, 770, 1.3), (400, 772, 1.2)]) + flowers([(700, 770, 0.8)])
    return s


def e5():
    s = sun(90, 85, 34) + hill(705, W, H, 15)
    s += csit(560, 725, 0.8, mood='happy', look=-1) + csit(380, 722, 0.7, mood='mischief', kind='raspi', look=-1)
    s += robin(120, 722, 0.42, 'worried', look=-1)
    s += f'<path d="M450,712 L520,712 M360,716 L420,716" fill="none" {ST} stroke-width="3" stroke-dasharray="14 10"/>'
    for i, (x, y) in enumerate(((290, 745), (250, 760), (210, 745), (170, 760))):
        s += paw(x, y, 0.55, -90)
    s += cloud(420, 90, 130) + tufts([(40, 770, 1.3), (660, 770, 1.2)])
    return s


def paw(x, y, k=1.0, ang=0):
    s = f'<g transform="translate({x},{y}) rotate({ang}) scale({k})"><ellipse cx="0" cy="8" rx="13" ry="10" fill="#fff" {ST} stroke-width="3"/>'
    for dx, dy in ((-16, -8), (-6, -17), (6, -17), (16, -8)):
        s += f'<ellipse cx="{dx}" cy="{dy}" rx="5" ry="6.5" fill="#fff" {ST} stroke-width="3"/>'
    return s + '</g>'


def e6():
    s = sun(660, 85, 34) + cloud(40, 50, 140) + hill(705, W, H, 15)
    s += robin(140, 722, 0.5, 'sad', tail='down')
    s += csit(430, 722, 0.85, mood='worried', look=-1)
    s += thought(300, 100, 340, 200, [(480, 330, 14), (470, 365, 9)])
    s += robin(470, 260, 0.2, 'smile') + csit(380, 260, 0.18, mood='happy', kind='neu')
    s += tufts([(50, 770, 1.3), (620, 772, 1.2)]) + flowers([(690, 770, 0.8)])
    return s


def e7():
    s = sun(90, 85, 34) + cloud(480, 50, 150) + hill(705, W, H, 15) + tree(650, 720, 0.9)
    s += hera_sit(330, 725, 1.0, 'smile') + robin(130, 722, 0.5, 'smile', look=1)
    s += bubble(250, 80, 400, 110, 'Ayudar no es quitarte|lo tuyo, es hacerlo juntas', 340, 380, 26)
    s += tufts([(40, 770, 1.3), (520, 772, 1.2)])
    return s


def e8():
    s = sun(660, 85, 32) + cloud(40, 50, 130) + hill(705, W, H, 15)
    s += shed(540, 700, 1.0)
    s += squirrel(150, 735, 0.9, 'sad')
    for x, y, a in ((375, 735, 20), (420, 750, -30), (460, 725, 10)):
        s += acorn(x, y, 1.0, a)
    s += f'<path d="M388,742 Q530,700 600,700" fill="none" {ST} stroke-width="3" stroke-dasharray="4 10"/>'
    s += bubble(40, 110, 300, 100, 'Mis bellotas|del invierno', 130, 440, 28)
    s += tufts([(260, 775, 1.2), (700, 772, 1.2)])
    return s


def e9():
    s = sun(90, 85, 32) + hill(705, W, H, 15)
    s += shed(500, 710, 1.0)
    s += csit(170, 725, 0.65, mood='worried', kind='raspi', look=1) + hera_sit(330, 728, 0.62, 'open')
    s += csit(660, 728, 0.55, mood='open')
    s += f'<path d="M545,710 L545,684 Q560,668 575,684 L575,710" fill="none" {ST} stroke-width="3" stroke-dasharray="3 7"/>'
    s += bubble(20, 100, 330, 100, 'Aquí no cabe|ni mi cabeza', 240, 400, 28)
    s += tufts([(60, 772, 1.3), (440, 774, 1.2)])
    return s


def e10():
    s = sun(660, 85, 32) + cloud(40, 50, 130) + hill(705, W, H, 15)
    s += csit(100, 725, 0.74, mood='happy') + csit(230, 725, 0.58, mood='silly', kind='neu') + csit(340, 725, 0.62, mood='mischief', kind='raspi')
    s += hera_sit(470, 728, 0.62, 'smile')
    s += robin(645, 722, 0.45, 'worried', look=-1)
    s += bubble(20, 110, 360, 100, 'Solo cabe alguien|muy pequeña', 150, 410, 28)
    s += f'<path d="M520,420 L600,560 M180,520 L520,520" fill="none" stroke="#fff" stroke-width="0"/>'
    s += tufts([(580, 775, 1.2), (40, 775, 1.3)])
    return s


def e11():
    s = sun(90, 85, 32) + cloud(480, 50, 150) + hill(705, W, H, 15)
    s += robin(250, 722, 0.48, 'worried', look=1)
    s += csit(520, 726, 0.88, mood='happy')
    s += bubble(30, 90, 300, 100, 'Yo puedo sola...|pero está oscuro', 230, 440, 24)
    s += bubble(400, 110, 320, 100, 'Voy contigo|hasta la puerta', 560, 400, 28)
    s += tufts([(60, 775, 1.3), (400, 775, 1.2)])
    return s


def e12():
    s = hill(705, W, H, 15) + sun(670, 80, 32)
    s += shed(540, 705, 1.0)
    s += csit(150, 725, 0.78, mood='smile') + robin(330, 725, 0.5, 'smile', look=1)
    s += hilo(345, 650, 160, 700, 20) + f'<path d="M150,656 L330,650" fill="none" stroke="#fff" stroke-width="0"/>'
    s += hilo(380, 690, 610, 695, 25)
    s += bubble(20, 110, 330, 100, 'Si tiras del hilo,|te sacamos', 140, 420, 26)
    s += heart(420, 560, 0.3) + tufts([(460, 775, 1.2), (40, 775, 1.3)])
    return s


def e13():
    # dentro del cobertizo, de noche
    s = f'<rect x="20" y="20" width="710" height="740" rx="24" fill="#fff" {ST}/>'
    s += cobweb(110, 90, 1.2) + cobweb(650, 100, 1.0)
    s += f'<path d="M30,690 L720,690" fill="none" {ST} stroke-width="4"/>'
    s += eyes_dark(180, 540, 1.0) + eyes_dark(540, 440, 0.8) + eyes_dark(300, 300, 0.55)
    s += f'<path d="M60,560 Q200,520 330,540" fill="none" {ST} stroke-width="3" stroke-dasharray="3 8"/>'
    s += robin(360, 700, 0.62, 'worried', look=1)
    s += hilo(300, 640, 40, 700, 10)
    s += tilo(600, 700, 0.55, 'smile') + sniff(600, 610, 0.9, -1)
    s += bubble(420, 60, 290, 100, 'A tu izquierda|huele a bellota', 590, 560, 24)
    return s


def sniff(x, y, k=1.0, side=1):
    s = ''
    for i in range(3):
        r = (18 + i * 16) * k
        s += f'<path d="M{x + side * r * .5:.0f},{y - r * .8:.0f} Q{x + side * r:.0f},{y:.0f} {x + side * r * .5:.0f},{y + r * .8:.0f}" fill="none" {ST} stroke-width="3"/>'
    return s


def e14():
    s = f'<rect x="20" y="20" width="710" height="740" rx="24" fill="#fff" {ST}/>'
    s += f'<path d="M30,690 L720,690" fill="none" {ST} stroke-width="4"/>'
    s += robin(250, 695, 0.6, 'smile', look=1)
    s += acorn(420, 640, 2.2, 10) + acorn(560, 660, 1.6, -20) + acorn(640, 640, 1.6, 20)
    s += f'<path d="M300,610 L370,640" fill="none" {ST} stroke-width="4"/>'
    s += hilo(210, 620, 40, 690, 10)
    s += f'<text x="375" y="140" {font(40, 700)} fill="#111">Una, dos, tres...</text>'
    s += star(150, 220, 12) + star(600, 220, 12)
    return s


def e15():
    s = sun(90, 85, 32) + cloud(480, 50, 150) + hill(705, W, H, 15)
    s += shed(560, 705, 0.9)
    s += csit(100, 728, 0.75, mood='open') + hera_sit(240, 730, 0.62, 'open') + csit(350, 728, 0.5, mood='mischief', kind='raspi')
    s += hilo(500, 690, 380, 700, 15)
    s += f'<path d="M400,700 L470,690 M440,712 L520,700" fill="none" {ST} stroke-width="4"/>'
    s += bubble(20, 100, 280, 90, '¡Tiramos!', 170, 410, 34)
    s += tufts([(60, 778, 1.3)])
    return s


def e16():
    s = sun(660, 85, 34) + cloud(40, 50, 140) + hill(705, W, H, 15)
    s += squirrel(120, 735, 1.0, 'happy')
    s += robin(380, 722, 0.65, 'smile')
    for x, y, a in ((520, 745, 10), (570, 762, -25), (620, 740, 15)):
        s += acorn(x, y, 1.2, a)
    s += heart(250, 300, 0.4) + heart(450, 280, 0.3) + star(600, 330, 14)
    s += bubble(250, 100, 300, 90, '¡Gracias,|pequeña!', 380, 400, 32)
    s += tufts([(40, 775, 1.3), (460, 775, 1.2)])
    return s


def e17():
    s = sun(90, 85, 32) + cloud(480, 50, 150) + hill(705, W, H, 15)
    s += csit(180, 722, 0.85, mood='mischief', kind='raspi')
    s += robin(500, 722, 0.55, 'happy')
    s += bubble(40, 90, 420, 110, 'Yo no cabía y tú sí.|Ser grande no sirve para todo', 200, 400, 24)
    s += tufts([(60, 775, 1.3), (620, 775, 1.2)]) + flowers([(380, 770, 0.8)])
    return s


def e18():
    s = sun(660, 85, 34) + cloud(40, 50, 140) + hill(705, W, H, 15)
    s += robin(150, 722, 0.5, 'smile')
    s += csit(400, 726, 0.8, mood='happy') + hera_sit(600, 730, 0.78, 'smile')
    s += bubble(30, 90, 400, 110, 'Puedo ser independiente|y tener amigas', 160, 420, 24)
    s += hilo(190, 640, 360, 640, 18) + hilo(440, 640, 560, 640, 18)
    s += heart(375, 300, 0.36) + tufts([(40, 775, 1.3), (300, 778, 1.2)])
    return s


def e19():
    s = sun(660, 85, 34) + cloud(40, 50, 140) + hill(705, W, H, 15)
    s += csit(580, 725, 0.62, mood='silly', kind='neu', look=-1)
    s += f'<path d="M520,705 Q430,690 380,725 Q330,760 270,735" fill="none" {ST} stroke-width="3" stroke-dasharray="3 8"/>'
    s += f'<ellipse cx="200" cy="700" rx="40" ry="38" fill="#fff" {ST}/><path d="M165,690 Q200,715 235,690 M170,720 Q200,700 230,720" fill="none" {ST} stroke-width="3"/>'
    s += robin(110, 725, 0.5, 'happy') + f'<path d="M150,745 L165,745" fill="none" {ST}/>'
    s += bubble(300, 110, 380, 100, 'Mi pelota se coló|por la verja', 580, 430, 26)
    s += f'<path d="M180,520 L200,600" fill="none" stroke="#fff" stroke-width="0"/>'
    s += fence(300, 480, 600, 90)
    s += tufts([(480, 778, 1.3), (30, 778, 1.3)])
    return s


def e20():
    s = sun(90, 85, 34) + cloud(480, 50, 150) + hill(705, W, H, 15)
    s += hera_sit(380, 728, 1.0, 'smile')
    s += robin(380, 405, 0.4, 'smile')
    s += csit(100, 728, 0.62, mood='joy') + csit(690, 728, 0.5, mood='mischief', kind='raspi') + csit(590, 728, 0.4, mood='silly', kind='neu')
    s += bubble(20, 100, 300, 90, '¡A hombros|se va mejor!', 200, 440, 28)
    s += tufts([(40, 778, 1.3), (700, 778, 1.2)])
    return s


def e21():
    s = moon(620, 110, 60) + star(100, 90, 16) + star(250, 150, 12) + twinkle(400, 80, 1.0) + star(520, 230, 12) + twinkle(160, 260, 1.0)
    s += hill(690, W, H, 20)
    s += cesta(375, 730, 1.2)
    s += robin(375, 700, 0.42, 'joy')
    s += csit(150, 722, 0.62, mood='happy') + csit(600, 722, 0.58, mood='happy', kind='raspi')
    s += heart(375, 330, 0.4)
    return s


SCENES = [e1, e2, e3, e4, e5, e6, e7, e8, e9, e10, e11, e12, e13, e14, e15, e16, e17, e18, e19, e20, e21]

# Tato, el caracol escondido (indice de escena: x, y). No debe taparse con otros dibujos.
HIDDEN = {0: (680, 330), 1: (690, 300), 2: (700, 300), 3: (700, 300), 4: (620, 400), 5: (700, 150), 6: (690, 400), 7: (700, 380),
          8: (60, 360), 9: (600, 340), 10: (700, 300), 11: (740, 480), 12: (80, 300), 13: (680, 400), 14: (680, 140), 15: (60, 440),
          16: (720, 450), 17: (700, 440), 18: (700, 300), 19: (700, 400), 20: (60, 300)}

TEXTOS = [
    "Robin había llegado al jardín de todos en pleno invierno, y esa primavera ya conocía cada rincón. Era tan pequeña que cabía en un cesto de la compra, pero se sentaba en lo alto del muro como si fuera la reina del jardín.",
    "Los amigos la querían mucho. «¡Qué monísima!», decía Neu a todas horas. Robin levantaba la barbilla: «Soy pequeña, pero no soy un bebé».",
    "Robin quería subir a la cesta para beber agua. Raspi le ofreció una pata. «Yo sola», dijo Robin. Tardó un buen rato, pero lo consiguió.",
    "Neu se fijó en algo. «Robin, no tienes colmillos de arriba». «Nací así», dijo ella, con la lengua fuera. «Por eso nunca pincho. Solo hago cosquillas».",
    "Salieron a pasear. Raspi daba pasos enormes y Robin, con sus patitas, trotaba para alcanzarla. Se quedó atrás sin decir nada.",
    "Lúa lo vio. Robin se esforzaba y se cansaba, pero no se quejaba. «Quizá no quiere que la ayuden», pensó, «pero tampoco quiere ir sola siempre».",
    "Hera, que sabía mucho de esperar y de plantar, le dijo a Robin: «Ayudar no es quitarte lo tuyo. Es hacerlo juntas. Y tú ayudas a los demás con lo que tú sabes hacer».",
    "Ese mismo día, Nuez llegó llorando. Sus bellotas del invierno habían rodado hasta el cobertizo y se habían colado por una rendija muy, muy estrecha.",
    "Raspi metió una pata. Hera, ni la nariz. Lúa probó con la cabeza y se quedó atascada un segundo. «Aquí no cabemos», suspiró Raspi.",
    "«Solo cabría alguien muy pequeña», dijo Neu. Y todos se volvieron despacito hacia Robin.",
    "Robin se asustó un poco. «Yo puedo sola... pero está oscuro». Lúa se sentó a su lado: «No hace falta que vayas sola. Voy contigo hasta la puerta».",
    "Le ataron un hilo de lana al cuello. «Si tiras, te sacamos», dijo Lúa. Robin respiró hondo, apretó los bigotes y se metió en la rendija.",
    "Dentro estaba muy oscuro. Robin no veía nada. Pero Tilo, el erizo, que cabía justito y tenía una nariz que lo olía todo, se coló detrás de ella. «¡A tu izquierda! ¡Huele a bellota!», le susurró.",
    "Robin encontró las bellotas. Eran más grandes que su cabeza. Las fue empujando una a una hacia la luz: «Una, dos, tres...».",
    "Cuando terminó, estaba agotada. Tiró del hilo muy flojito, y fuera todos tiraron a la vez. ¡Plof! Robin salió despeinada y llena de polvo.",
    "Nuez lloró, pero esta vez de alegría. Abrazó a Robin con bellota y todo. «¡Gracias, pequeña!». Robin sonrió, sin colmillos y con la lengüita fuera.",
    "Raspi sacudió la cabeza. «Yo no cabía y tú sí. Ser grande no sirve para todo». Robin se rio: «Y ser pequeña, tampoco». Se rieron las dos.",
    "Robin lo pensó esa tarde. «Puedo ser independiente y tener amigas», dijo. «Soy yo sola quien decide. Pero no siempre tengo que hacerlo sola».",
    "Desde entonces, Robin se metía por sitios donde los demás no llegaban. A Neu se le coló la pelota por la verja, y a Robin le encantó ir a buscarla.",
    "Y cuando iban de paseo, Hera la subía a sus hombros. Ya no se quedaba atrás. Y le gustaba que la llevaran, porque ahora elegía ella.",
    "Esa noche, Robin se durmió enroscada en su cesta, con la cola sobre la nariz. Era pequeña, independiente y monísima. Todo a la vez, y todo muy suyo.",
]
