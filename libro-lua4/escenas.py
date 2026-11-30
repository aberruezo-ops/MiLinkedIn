# Libro 5: "Lúa y la Navidad". Lienzo de cada escena: 750 x 780.
from erizo import *

W, H = 750, 780
R = 'robin'


def csit(cx, g, s=1.0, **kw):
    return cat_sit(cx, g - 272 * s, s, **kw)


def robin(cx, g, s=0.45, mood='smile', **kw):
    return csit(cx, g, s, mood=mood, kind=R, **kw)


def tufts(pts):
    return ''.join(grass(x, y, k) for x, y, k in pts)


def copos(pts, k=1.0):
    s = ''
    for x, y in pts:
        for a in (0, 60, 120):
            r = math.radians(a)
            s += f'<path d="M{x - math.cos(r) * 11 * k:.0f},{y - math.sin(r) * 11 * k:.0f} L{x + math.cos(r) * 11 * k:.0f},{y + math.sin(r) * 11 * k:.0f}" fill="none" {ST} stroke-width="2.8"/>'
    return s


def nieve(x0, x1, g):
    """Montoncitos de nieve sobre el suelo."""
    s = ''
    x = x0
    i = 0
    while x < x1:
        w = 70 + (i % 3) * 25
        s += f'<path d="M{x},{g} Q{x + w / 2},{g - 22 - (i % 2) * 8} {x + w},{g}" fill="none" {ST} stroke-width="3"/>'
        x += w + 40
        i += 1
    return s


def abeto(x, g, k=1.0, adorno=True):
    s = f'<rect x="{x - 14 * k}" y="{g - 30 * k}" width="{28 * k}" height="{30 * k}" fill="#fff" {ST}/>'
    for i, (w, y) in enumerate(((150, 50), (115, 120), (80, 180))):
        s += f'<path d="M{x - w * k},{g - y * k} L{x},{g - (y + 100) * k} L{x + w * k},{g - y * k} Z" fill="#fff" {ST}/>'
    s += star(x, g - 290 * k, 22 * k)
    if adorno:
        for dx, dy in ((-60, 70), (50, 90), (-20, 140), (35, 170), (-5, 215)):
            s += f'<circle cx="{x + dx * k}" cy="{g - dy * k}" r="{10 * k}" fill="#fff" {ST} stroke-width="3"/>'
        s += f'<path d="M{x - 80 * k},{g - 60 * k} Q{x - 10 * k},{g - 90 * k} {x + 80 * k},{g - 58 * k}" fill="none" {ST} stroke-width="3" stroke-dasharray="5 7"/>'
    return s


def regalo(x, g, k=1.0, lazo=True):
    s = f'<rect x="{x - 40 * k}" y="{g - 55 * k}" width="{80 * k}" height="{55 * k}" fill="#fff" {ST}/>'
    s += f'<path d="M{x},{g - 55 * k} L{x},{g}" fill="none" {ST}/>'
    if lazo:
        s += f'<path d="M{x},{g - 55 * k} Q{x - 32 * k},{g - 95 * k} {x - 8 * k},{g - 58 * k} Q{x + 32 * k},{g - 95 * k} {x},{g - 55 * k}" fill="#fff" {ST} stroke-width="3.4"/>'
    return s


def estrella_papel(x, y, r=26, texto=''):
    s = star(x, y, r)
    return s


def mesa(x, g, w=380, h=90):
    s = f'<rect x="{x - w / 2}" y="{g - h}" width="{w}" height="18" rx="6" fill="#fff" {ST}/>'
    for dx in (-w / 2 + 30, w / 2 - 30):
        s += f'<path d="M{x + dx},{g - h + 18} L{x + dx},{g}" fill="none" {ST} stroke-width="7"/>'
    return s


def luces(x0, x1, y, sag=30, n=9):
    s = f'<path d="M{x0},{y} Q{(x0 + x1) / 2},{y + sag * 2} {x1},{y}" fill="none" {ST} stroke-width="3"/>'
    for i in range(n + 1):
        t = i / n
        px = x0 + (x1 - x0) * t
        py = y + 2 * sag * t * (1 - t) * 2 * .5 * 2
        s += f'<circle cx="{px:.0f}" cy="{py + 10:.0f}" r="8" fill="#fff" {ST} stroke-width="3"/>'
    return s


def musgo(x, g, k=1.0):
    return f'<path d="M{x - 60 * k},{g} Q{x - 40 * k},{g - 24 * k} {x - 15 * k},{g - 8 * k} Q{x + 10 * k},{g - 30 * k} {x + 40 * k},{g - 10 * k} Q{x + 55 * k},{g - 22 * k} {x + 65 * k},{g} Z" fill="#fff" {ST}/>'


def zzz(x, y, k=1.0):
    return f'<text x="{x}" y="{y}" {font(34 * k, 700)} fill="#111">Z</text><text x="{x + 26 * k}" y="{y - 26 * k}" {font(26 * k, 700)} fill="#111">z</text><text x="{x + 46 * k}" y="{y - 46 * k}" {font(20 * k, 700)} fill="#111">z</text>'


def estrella_nota(x, y, k=1.0):
    return f'<path d="M{x},{y} q{10 * k},{-20 * k} {20 * k},0 t{20 * k},0" fill="none" {ST} stroke-width="3"/>'


def paw(x, y, k=1.0, ang=0):
    s = f'<g transform="translate({x},{y}) rotate({ang}) scale({k})"><ellipse cx="0" cy="8" rx="13" ry="10" fill="#fff" {ST} stroke-width="3"/>'
    for dx, dy in ((-16, -8), (-6, -17), (6, -17), (16, -8)):
        s += f'<ellipse cx="{dx}" cy="{dy}" rx="5" ry="6.5" fill="#fff" {ST} stroke-width="3"/>'
    return s + '</g>'


def casa_hojas(x, g, k=1.0):
    return leaf_house(x, g, k)


# --------------------------------------------------------------------- escenas
def e1():
    s = cloud(40, 50, 150) + cloud(480, 70, 170) + hill(705, W, H, 15) + nieve(20, 740, 705)
    s += copos([(120, 200), (260, 280), (380, 160), (520, 300), (640, 200), (200, 400), (560, 430), (90, 500), (690, 520), (400, 450)], 1.3)
    s += csit(375, 725, 0.95, mood='open', look=1)
    s += abeto(120, 735, 0.45, False) + abeto(650, 740, 0.4, False)
    return s


def e2():
    s = cloud(40, 50, 150) + hill(705, W, H, 15) + nieve(20, 740, 705)
    s += bird(160, 540, 0.9, 'open') + copos([(60, 300), (300, 200), (650, 280), (450, 470)], 1.1)
    s += hera_sit(520, 728, 0.85, 'smile') + csit(330, 726, 0.7, mood='happy', look=-1)
    s += bubble(20, 80, 330, 100, '¡Hay luces y|canciones!', 170, 460, 28)
    s += luces(380, 740, 200, 30, 7) + estrella_nota(100, 330, 1.2)
    return s


def e3():
    s = cloud(40, 50, 150) + hill(705, W, H, 15) + nieve(20, 740, 705)
    s += csit(300, 725, 0.9, mood='worried', look=1)
    s += thought(360, 70, 330, 240, [(360, 350, 14), (345, 385, 9)])
    s += f'<text x="525" y="230" {font(100, 700)} fill="#111">?</text>'
    s += regalo(120, 735, 0.9) + copos([(560, 450), (650, 520), (100, 350)], 1.2)
    return s


def e4():
    s = cloud(40, 50, 150) + hill(705, W, H, 15) + nieve(20, 740, 705)
    s += hera_sit(500, 728, 1.0, 'smile') + csit(180, 725, 0.8, mood='open', look=1)
    s += bubble(20, 70, 400, 110, 'Los mejores regalos|se hacen con cariño', 480, 330, 26)
    s += regalo(90, 740, 0.6, False) + copos([(300, 330), (680, 300)], 1.1)
    return s


def e5():
    s = f'<rect x="20" y="20" width="710" height="740" rx="24" fill="#fff" {ST}/>'
    s += f'<path d="M30,640 L720,640" fill="none" {ST} stroke-width="4"/>'
    s += csit(260, 650, 0.8, mood='happy', look=1)
    for x, y, r in ((520, 560, 40), (610, 600, 32), (450, 610, 28), (560, 480, 24)):
        s += star(x, y, r)
    s += f'<path d="M400,650 L720,650" fill="none" stroke="#fff" stroke-width="0"/>'
    s += f'<path d="M80,160 L190,160 L190,290 L80,290 Z" fill="#fff" {ST}/><path d="M95,190 L175,190 M95,215 L160,215 M95,240 L170,240" fill="none" {ST} stroke-width="3"/>'
    s += luces(250, 700, 90, 25, 9)
    return s


def e6():
    s = hill(705, W, H, 15) + nieve(20, 740, 705) + cloud(40, 50, 140)
    s += csit(110, 725, 0.62, mood='silly', kind='neu', look=1) + robin(260, 725, 0.5, 'happy', look=-1)
    s += squirrel(430, 735, 0.8, 'happy') + csit(600, 726, 0.62, mood='mischief', kind='raspi', look=-1)
    s += f'<path d="M570,640 Q620,600 670,640" fill="none" {ST} stroke-width="3" stroke-dasharray="3 7"/>'
    s += bubble(300, 90, 300, 90, 'Es un secreto...', 440, 420, 30) + regalo(690, 740, 0.5)
    return s


def e7():
    s = cloud(40, 50, 140) + hill(705, W, H, 15) + nieve(20, 740, 705)
    s += abeto(375, 740, 1.2)
    s += csit(120, 726, 0.7, mood='joy') + robin(220, 726, 0.45, 'happy') + hera_sit(600, 730, 0.7, 'smile') + squirrel(690, 740, 0.6, 'happy')
    s += bird(500, 480, 0.8, 'happy') + luces(40, 330, 140, 25, 6)
    return s


def e8():
    s = cloud(40, 50, 140) + hill(705, W, H, 15) + nieve(20, 740, 705)
    s += leaf_house(540, 725, 1.1)
    s += robin(180, 726, 0.55, 'worried', look=1) + csit(340, 726, 0.8, mood='worried', look=1)
    s += bubble(40, 80, 220, 80, '¿Y Tilo?', 170, 420, 34)
    s += copos([(450, 300), (620, 360), (680, 200)], 1.1)
    return s


def e9():
    s = hill(705, W, H, 15) + nieve(20, 740, 705) + cloud(40, 50, 140)
    s += leaf_house(540, 725, 1.1)
    s += zzz(540, 540, 1.1)
    s += hera_sit(220, 730, 0.95, 'smile') + robin(60, 726, 0.4, 'worried')
    s += bubble(20, 60, 450, 130, 'Los erizos duermen|todo el invierno', 260, 360, 26)
    s += copos([(460, 300), (640, 250)], 1.1)
    return s


def e10():
    s = hill(705, W, H, 15) + nieve(20, 740, 705) + cloud(500, 50, 150)
    s += leaf_house(500, 725, 1.3) + musgo(350, 725, 1.0) + musgo(650, 725, 0.9) + leaf_pile(260, 735, 0.7)
    s += csit(110, 726, 0.7, mood='smile', look=1) + robin(200, 726, 0.42, 'smile', look=1) + squirrel(690, 745, 0.7, 'happy')
    for i, x in enumerate((300, 340, 380, 420)):
        s += paw(x, 765 - (i % 2) * 12, 0.5, 90)
    s += f'<text x="500" y="500" {font(38, 700)} fill="#111">shhh...</text>'
    return s


def e11():
    s = hill(705, W, H, 15) + nieve(20, 740, 705) + cloud(40, 50, 140)
    s += bird(130, 480, 1.0, 'open')
    s += thought(230, 40, 480, 300, [(260, 350, 12), (240, 385, 8)])
    for x, g, k in ((340, 260, 1.5), (450, 270, 1.8), (570, 260, 1.3), (500, 190, 1.2)):
        s += regalo(x, g, k)
    s += csit(400, 726, 0.8, mood='worried', look=-1) + hera_sit(600, 730, 0.7, 'open')
    return s


def e12():
    s = hill(705, W, H, 15) + nieve(20, 740, 705) + cloud(500, 50, 150)
    s += abeto(560, 735, 0.9)
    s += csit(200, 725, 0.85, mood='sad', tail='down', look=1)
    s += star(100, 330, 16) + star(110, 260, 14) + star(150, 300, 12)
    s += bubble(20, 70, 330, 100, 'Los míos no|son nada', 170, 420, 30)
    s += copos([(440, 350), (680, 200)], 1.1)
    return s


def e13():
    s = hill(705, W, H, 15) + nieve(20, 740, 705) + cloud(40, 50, 140)
    s += csit(150, 726, 0.8, mood='sad', tail='down')
    s += robin(320, 726, 0.5, 'smile', look=-1) + hera_sit(560, 730, 0.9, 'smile')
    s += bubble(20, 70, 350, 100, 'A mí me cabe en|una pata y lo quiero', 330, 400, 22)
    s += bubble(370, 100, 340, 110, 'Un regalo vale por|lo que quiere decir', 560, 380, 22)
    return s


def e14():
    s = hill(705, W, H, 15) + nieve(20, 740, 705) + cloud(500, 50, 150)
    s += fence(100, 560, 640, 90)
    s += rabbit(330, 650, 0.9, 'sad') + copos([(150, 300), (350, 200), (620, 350), (500, 480)], 1.3)
    s += csit(640, 726, 0.6, mood='worried', look=-1) + robin(100, 726, 0.4, 'worried', look=1)
    s += bubble(110, 90, 280, 100, 'Esta noche|estoy sola', 330, 480, 28)
    return s


def e15():
    s = hill(705, W, H, 15) + nieve(20, 740, 705) + cloud(40, 50, 140)
    s += abeto(620, 735, 0.85)
    s += csit(250, 726, 0.9, mood='joy') + rabbit(430, 735, 0.8, 'happy')
    s += bubble(20, 60, 400, 110, '¡Aquí cabe|todo el mundo!', 240, 380, 30)
    s += heart(560, 330, 0.36) + copos([(60, 400), (700, 300)], 1.1)
    return s


def e16():
    s = hill(705, W, H, 15) + nieve(20, 740, 705) + moon(640, 110, 50) + star(120, 90, 14) + star(300, 160, 12) + twinkle(500, 80, 1.0)
    s += abeto(375, 600, 0.8)
    s += csit(110, 700, 0.55, mood='happy') + robin(200, 700, 0.4, 'happy') + hera_sit(310, 705, 0.5, 'smile') + csit(440, 700, 0.5, mood='mischief', kind='raspi')
    s += csit(540, 700, 0.45, mood='silly', kind='neu') + rabbit(625, 705, 0.5, 'happy') + squirrel(700, 705, 0.45, 'happy')
    s += mesa(375, 760, 700, 100)
    for x in (110, 220, 330, 440, 550, 650):
        s += star(x, 676, 14)
    return s


def e17():
    s = hill(705, W, H, 15) + nieve(20, 740, 705) + moon(640, 100, 45) + star(100, 80, 14) + star(330, 130, 12)
    s += abeto(120, 735, 0.7)
    s += csit(400, 726, 0.95, mood='silly', kind='neu', look=-1, tail='up')
    s += bubble(250, 50, 270, 80, '¡Gran función!', 400, 250, 30)
    s += robin(640, 728, 0.42, 'happy') + squirrel(560, 738, 0.55, 'happy')
    s += star(300, 400, 14) + star(520, 380, 12) + heart(600, 300, 0.3)
    return s


def e18():
    s = hill(705, W, H, 15) + nieve(20, 740, 705) + moon(640, 100, 45) + star(100, 80, 14)
    s += abeto(375, 740, 0.85)
    s += robin(180, 728, 0.5, 'happy') + hera_sit(300, 733, 0.7, 'smile')
    s += regalo(260, 700, 0.4)
    s += csit(520, 726, 0.7, mood='smile') + csit(640, 726, 0.6, mood='mischief', kind='raspi')
    s += heart(240, 380, 0.3) + heart(600, 380, 0.3) + f'<path d="M545,600 Q585,580 610,605" fill="none" {ST} stroke-width="3" stroke-dasharray="3 7"/>'
    return s


def e19():
    s = hill(705, W, H, 15) + nieve(20, 740, 705) + moon(640, 100, 45) + star(100, 80, 14)
    s += csit(150, 726, 0.9, mood='joy')
    for x, y, r in ((300, 560, 34), (360, 480, 28), (440, 570, 30)):
        s += star(x, y, r)
    s += csit(580, 726, 0.8, mood='mischief', kind='raspi', look=-1)
    s += bubble(380, 60, 320, 110, '«Eres la que siempre|tiene una idea»', 570, 400, 22)
    s += heart(650, 330, 0.3) + star(80, 330, 12)
    return s


def e20():
    s = hill(705, W, H, 15) + nieve(20, 740, 705) + moon(100, 110, 50) + star(300, 70, 12) + star(560, 140, 14) + twinkle(450, 220, 1.0)
    s += abeto(375, 740, 0.75)
    s += bird(375, 360, 0.9, 'open')
    s += csit(80, 726, 0.6, mood='open') + hera_sit(215, 732, 0.5, 'smile') + robin(520, 728, 0.4, 'open') + csit(610, 726, 0.45, mood='open', kind='neu')
    s += estrella_nota(150, 240, 1.4) + estrella_nota(560, 280, 1.4) + estrella_nota(250, 170, 1.0) + estrella_nota(500, 210, 1.0)
    s += rabbit(710, 735, 0.42, 'happy')
    return s


def e21():
    s = moon(620, 110, 60) + star(100, 90, 16) + star(250, 150, 12) + twinkle(400, 80, 1.0) + star(520, 230, 12) + twinkle(160, 260, 1.0)
    s += hill(705, W, H, 15) + nieve(20, 740, 705)
    s += leaf_house(590, 725, 1.0) + star(590, 665, 18)
    s += csit(150, 726, 0.8, mood='smile', look=1) + robin(300, 726, 0.45, 'smile', look=1)
    s += zzz(570, 540, 0.9) + heart(375, 360, 0.36)
    s += bubble(40, 60, 420, 100, 'Feliz Navidad, Tilo.|Duerme tranquilo', 200, 420, 24)
    return s


SCENES = [e1, e2, e3, e4, e5, e6, e7, e8, e9, e10, e11, e12, e13, e14, e15, e16, e17, e18, e19, e20, e21]

# Rojillo, el petirrojo escondido (indice de escena: x, y_pies)
HIDDEN = {0: (680, 330), 1: (700, 480), 2: (100, 300), 3: (700, 320), 4: (130, 520), 5: (80, 290), 6: (700, 330), 7: (680, 520),
          8: (700, 440), 9: (80, 400), 10: (700, 440), 11: (700, 400), 12: (60, 560), 13: (680, 260), 14: (90, 460), 15: (80, 260),
          16: (700, 440), 17: (80, 440), 18: (700, 260), 19: (60, 330), 20: (80, 300)}

TEXTOS = [
    "Una mañana de diciembre, los primeros copos de nieve cayeron sobre el jardín de todos. Lúa los miró caer con los ojos muy abiertos. «Ya huele a Navidad», dijo.",
    "Pipa llegó volando con una noticia. «¡Las casas de los humanos están llenas de luces y de canciones!». Hera sonrió: «La Navidad es un tiempo para dar y para compartir».",
    "A Lúa se le ocurrió una idea: regalar algo a cada amigo. Pero no tenía dinero, ni tienda, ni lazos. «¿Qué puede regalar una gata?», se preguntó.",
    "Hera le dio una pista. «Los mejores regalos se hacen con las manos y con cariño. No hace falta que sean grandes. Hace falta que sean para alguien».",
    "Lúa se puso manos a la obra. Recortó una estrella de papel para cada amigo. En cada una escribió su nombre y una cosa buena que veía en él o en ella.",
    "Los demás también tenían secretos. Neu ensayaba una función de chistes. Robin cosía un cojín con lavanda. Nuez tostaba bellotas. Raspi dibujaba escondida detrás del cobertizo.",
    "Entre todos eligieron un abeto pequeño y lo adornaron con piñas, bayas rojas, bellotas pintadas y una guirnalda de lucecitas que Pipa había encontrado.",
    "Cuando estaba todo listo, Robin preguntó: «¿Y Tilo?». La casita de hojas estaba muy silenciosa. Nadie lo había visto desde hacía semanas.",
    "Hera lo explicó: «Los erizos duermen todo el invierno. Se llama hibernar. Si lo despertamos, gastará fuerzas que necesita para llegar a la primavera». Desde dentro se oyó un ronquidito muy suave.",
    "Querían hacerle un regalo a Tilo, pero Tilo no podía abrirlo. Así que le taparon la casita con más hojas y musgo, caminando de puntillas, sin hacer ruido. A veces el mejor regalo es cuidar.",
    "El día antes de Nochebuena, Pipa volvió de una ventana con los ojos como platos. «¡Había regalos enormes, más grandes que Hera!». A Lúa se le encogió el corazón.",
    "Lúa miró su montoncito de estrellas de papel y se sintió muy pequeña. «Los míos no son nada», murmuró, y se sentó sola bajo el árbol.",
    "Robin se sentó a su lado con su cojincito. «A mí me cabe en una pata y es lo que más quiero», dijo. Hera añadió: «Un regalo no vale por lo que mide, sino por lo que quiere decir».",
    "Esa tarde, un bulto blanco apareció junto a la verja. Era Trébol, la conejita. «Mi familia está lejos y esta noche estoy sola», dijo con las orejas gachas.",
    "Lúa se levantó de un salto. «¿Sola en Nochebuena? ¡Ni hablar! Aquí cabe todo el mundo». Y le hizo un sitio junto a ella, bajo el árbol.",
    "Llegó la Nochebuena. Nevaba muy flojito. Pusieron una mesa bajo el árbol, con bellotas, zanahorias, pescado y mucho cariño. Había una estrella de papel en cada plato.",
    "Neu se levantó y hizo su función: rodó, se cayó, puso voz de monstruo y confundió a todos con sus chistes. Se rieron tanto que Nuez se atragantó con una bellota. «Mi regalo son vuestras risas», dijo Neu.",
    "Robin le dio a Hera su cojín de lavanda. Raspi le dio a Lúa un dibujo de todas sus aventuras. «Lo hice a escondidas», dijo. «Y sin romper nada». Y todas se rieron.",
    "Entonces Lúa repartió sus estrellas. En cada una había una frase bonita. Raspi leyó la suya en voz alta: «Eres la que siempre tiene una idea». Y se le puso la cara colorada.",
    "Pipa empezó a cantar un villancico y todos la siguieron, cada uno a su manera. Cantaban fatal, pero muy contentos. Trébol se secó una lagrimita, de las buenas.",
    "A medianoche salieron de puntillas hasta la casita de Tilo. Lúa dejó una estrella en la puerta: «Feliz Navidad, Tilo. Duerme tranquilo». El mejor regalo era no estar solos, y tener un sitio para todos.",
]
