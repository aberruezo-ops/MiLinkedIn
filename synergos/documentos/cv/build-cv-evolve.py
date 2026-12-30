# CV de Evolve, diseño v2 (30 dic 2026). Genera cv-evolve.tpl.html con el marcador __FOTO__.
CSS = '''
@font-face{font-family:Fr;src:url('file:///home/user/MiLinkedIn/synergos/imagenes/fonts/Fraunces.ttf');font-weight:100 900}
@page{size:A4;margin:0}
:root{--ink:#16231B;--mute:#5E665F;--rule:#DAD6C8;--verde:#2C6D3F;--dk:#16382A;--dk2:#1F4B37;--gold:#C89A2A;--cream:#F6F2E8;--tint:#F1F3EC}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:210mm;background:#fff;color:var(--ink);font-family:'Bitstream Charter','Charter','Liberation Serif',serif;font-size:8.5pt;line-height:1.38;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:210mm;height:297mm;overflow:hidden;page-break-after:always;position:relative}
.page:last-child{page-break-after:auto}
.sans{font-family:Inter,'Liberation Sans',sans-serif}
.band{background:linear-gradient(120deg,var(--dk) 0%,var(--dk2) 100%);color:#F6F2E8;padding:10mm 16mm 6.5mm 16mm;position:relative}
.band:after{content:"";position:absolute;left:16mm;right:16mm;bottom:0;height:.5mm;background:var(--gold)}
.hd{display:grid;grid-template-columns:1fr 36mm;column-gap:8mm;align-items:center}
h1{font-family:Fr,'Liberation Serif',serif;font-weight:300;font-size:31pt;line-height:1.02;letter-spacing:-.5pt;color:#FBF8F0}
h1 b{font-weight:600;color:#E7C25A}
.role{font-family:Fr,'Liberation Serif',serif;font-style:italic;font-size:12pt;line-height:1.25;margin-top:3.2mm;color:#E7C25A}
.contact{display:flex;gap:0;margin-top:5mm;font-family:Inter,'Liberation Sans',sans-serif;font-size:7.2pt;color:#DDE6DF;letter-spacing:.2pt}
.contact span+span{margin-left:4mm;padding-left:4mm;border-left:.25mm solid rgba(231,194,90,.55)}
.foto{width:35mm;height:35mm;border-radius:50%;background:#ccc url(data:image/jpeg;base64,__FOTO__) center/cover;justify-self:end;box-shadow:0 0 0 .8mm var(--dk),0 0 0 1.5mm var(--gold)}
.body{padding:0 16mm}
.sec{margin-top:4.4mm}
.st{font-family:Inter,'Liberation Sans',sans-serif;font-size:6.9pt;font-weight:600;letter-spacing:1.6pt;text-transform:uppercase;color:var(--verde);display:flex;align-items:center;gap:3mm;margin-bottom:2.6mm}
.st:after{content:"";flex:1;height:.25mm;background:var(--rule)}
p{margin-bottom:1.8mm}
.lead{font-family:Fr,'Liberation Serif',serif;font-size:11.2pt;line-height:1.38;font-weight:380;color:var(--ink)}
.apt{display:grid;grid-template-columns:1fr 1fr 1fr;gap:3.6mm 6mm}
.apt div{border-top:.35mm solid var(--gold);padding-top:1.6mm}
.apt em{font-family:Fr,'Liberation Serif',serif;font-style:normal;font-size:9.5pt;color:var(--gold);font-weight:500;margin-right:1.2mm}
.apt h3{font-family:Fr,'Liberation Serif',serif;font-weight:600;font-size:9pt;line-height:1.2;color:var(--ink);margin-bottom:.8mm}
.apt p{font-size:7.9pt;line-height:1.33;margin:0;color:#2E342F}
.job .ti{font-family:Fr,'Liberation Serif',serif;font-weight:600;font-size:11pt;line-height:1.2}
.job .co{display:flex;justify-content:space-between;font-style:italic;color:var(--mute);font-size:8.4pt;margin:.6mm 0 2mm}
.job .co .dt{font-style:normal}
.dt{font-family:Inter,'Liberation Sans',sans-serif;font-size:7pt;color:var(--mute);letter-spacing:.2pt;font-variant-numeric:tabular-nums}
.fig{display:flex;margin:1.2mm 0 2.4mm;border-top:.25mm solid var(--rule);border-bottom:.25mm solid var(--rule)}
.fig div{flex:1;padding:1.8mm 2mm 1.6mm;font-family:Inter,'Liberation Sans',sans-serif;font-size:6.3pt;line-height:1.2;color:var(--mute)}
.fig div+div{border-left:.25mm solid var(--rule)}
.fig b{display:block;font-family:Fr,'Liberation Serif',serif;font-weight:400;font-size:15pt;line-height:1.1;color:var(--verde);white-space:nowrap;margin-bottom:.4mm}
.box{background:var(--cream);border-left:.9mm solid var(--gold);padding:2.4mm 4mm 1.4mm;margin:1.4mm 0 2.2mm}
.box .ti{font-family:Fr,'Liberation Serif',serif;font-weight:600;font-size:9.8pt;margin-bottom:.8mm}
ul.b{list-style:none}
ul.b li{position:relative;padding-left:3.4mm;margin-bottom:.9mm}
ul.b li:before{content:"";position:absolute;left:.2mm;top:.62em;width:1.1mm;height:1.1mm;background:var(--gold);transform:rotate(45deg)}
.old{margin-bottom:1.5mm}
.old .r{display:flex;justify-content:space-between;align-items:baseline;gap:4mm}
.old .ti{font-family:Fr,'Liberation Serif',serif;font-weight:600;font-size:9.2pt}
.old p{margin:0;font-size:7.9pt}
.met{background:#1F1D1A;color:#EEF2EC;padding:4.5mm 16mm 0 16mm;position:relative}
.met .stripe{display:flex;height:1.6mm;margin:3.6mm -16mm 0 -16mm}
.met .stripe i{flex:1;display:block}
.mt{display:grid;grid-template-columns:56mm 1fr;column-gap:8mm;align-items:center}
.mt img{width:56mm;display:block}
.met .k{font-family:Inter,'Liberation Sans',sans-serif;font-size:6.6pt;font-weight:600;letter-spacing:1.8pt;text-transform:uppercase;color:#7CC090}
.met .q{font-family:Fr,'Liberation Serif',serif;font-weight:300;font-size:25pt;line-height:1.05;letter-spacing:-.4pt;color:#FBF8F0;margin-top:1.4mm}
.met .q i{font-style:italic;color:#7CC090;font-weight:400}
.met p{font-size:8.2pt;line-height:1.38;color:#D2DAD4;margin:2mm 0 2.6mm}
.pil{display:grid;grid-template-columns:1fr 1fr 1fr;gap:0 5mm;margin-bottom:2.8mm}
.pil div{border-top:1.1mm solid;padding-top:1.6mm}
.pil .c1{border-color:#7CC090}.pil .c2{border-color:#B5512A}.pil .c3{border-color:#C89A2A}
.pil h4{font-family:Fr,'Liberation Serif',serif;font-weight:500;font-size:9.6pt;color:#FBF8F0;margin-bottom:.5mm}
.pil p{font-size:7.6pt;line-height:1.34;color:#C7D1CA;margin:0}
.flow{display:flex;align-items:flex-start;justify-content:space-between;position:relative;margin:0 0 1.6mm}
.flow:before{content:"";position:absolute;left:4mm;right:4mm;top:4mm;height:.3mm;background:rgba(124,192,144,.55)}
.ph{width:25mm;text-align:center;position:relative}
.ph i{display:flex;align-items:center;justify-content:center;width:8mm;height:8mm;margin:0 auto 1.3mm;border-radius:50%;background:#1F1D1A;border:.35mm solid #7CC090;font-family:Fr,'Liberation Serif',serif;font-style:normal;font-size:10pt;color:#7CC090}
.ph b{display:block;font-family:Fr,'Liberation Serif',serif;font-weight:500;font-size:9pt;color:#FBF8F0}
.ph span{display:block;font-family:Inter,'Liberation Sans',sans-serif;font-size:6.1pt;line-height:1.25;color:#AEBBB2;margin-top:.3mm}
.gate{width:2.6mm;height:2.6mm;background:#C89A2A;transform:rotate(45deg);margin-top:2.7mm;position:relative}
.gcap{font-family:Inter,'Liberation Sans',sans-serif;font-size:6.5pt;color:#AEBBB2;text-align:center;letter-spacing:.2pt}
.cols3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:0 6mm}
.cols3 h4{font-family:Inter,'Liberation Sans',sans-serif;font-size:6.6pt;font-weight:600;letter-spacing:1pt;text-transform:uppercase;color:var(--ink);margin-bottom:1.2mm}
.cols3 p,.cols3 li{font-size:7.8pt;line-height:1.32;margin-bottom:.9mm}
.cols3 ul{list-style:none}
.chips{display:flex;flex-wrap:wrap;gap:1mm;margin:0 0 1.4mm}
.chips span{font-family:Inter,'Liberation Sans',sans-serif;font-size:6.4pt;background:var(--tint);border:.2mm solid var(--rule);padding:.5mm 2mm;color:var(--ink)}
.top2{background:#1F1D1A;color:#DDE6DF;padding:3.6mm 16mm 3.2mm;display:flex;justify-content:space-between;font-family:Inter,'Liberation Sans',sans-serif;font-size:6.8pt;letter-spacing:.3pt}
.top2 b{font-weight:600;color:#E7C25A}
.met{padding:5mm 16mm 5mm 16mm}
.foot{position:absolute;left:16mm;right:16mm;bottom:6mm;display:flex;justify-content:space-between;border-top:.3mm solid var(--gold);padding-top:1.8mm;font-family:Inter,'Liberation Sans',sans-serif;font-size:6.5pt;color:var(--mute);letter-spacing:.2pt}
.kw{font-size:7.6pt;line-height:1.38;color:#2E342F;margin:0}
'''
HTML = '''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Alejandro Berruezo Márquez, CV</title><style>__CSS__</style></head><body>
<div class="page">
<div class="band">
  <div class="hd">
    <div><h1>Alejandro<br><b>Berruezo</b> Márquez</h1>
    <div class="role">Adopción de IA, transformación digital y gobierno de programas</div></div>
    <div class="foto" role="img" aria-label="Alejandro Berruezo"></div>
  </div>
  <div class="contact"><span>Madrid</span><span>+34 620 316 370</span><span>aberruezo@gmail.com</span><span>linkedin.com/in/alejandro-berruezo</span></div>
</div>
<div class="body">

<div class="sec" style="margin-top:5mm">
  <p class="lead">Llevo 30 años haciendo que la tecnología llegue al trabajo real en organizaciones con muchos actores y mucha regulación: sector público, banca privada, industria y servicios.</p>
  <p>Combino análisis, asesoría y gobierno de programas y plataformas con desarrollo de negocio. He dirigido equipos de hasta 25 personas, programas de más de 300 profesionales y ofertas de gran tamaño. Soy ingeniero informático y hoy me dedico al aterrizaje y la puesta en marcha de los modelos que implanto, hasta que alcanzan velocidad de crucero. Lo he formalizado en Synergós, mi método propio para dirigir transformaciones con IA, que publico cada semana.</p>
</div>

<div class="sec"><div class="st">Lo que aporto</div><div class="apt">
  <div><h3><em>01</em>Gobierno de programas</h3><p>Gobierno de la transformación digital de la GISS: un programa de más de 300 profesionales entre ingeniería, arquitectura, producto, operaciones y dirección del cliente.</p></div>
  <div><h3><em>02</em>Preventa y negocio</h3><p>Más de 500 M€ en ofertas lideradas, con adjudicación cercana al 50 %, y propuestas de más de 30 M€. En Getronics, 3.800 oportunidades al año.</p></div>
  <div><h3><em>03</em>Alianzas y ecosistemas</h3><p>Más de 30 partners al año con planes conjuntos en Getronics, con cerca de un 12 % más de oportunidades.</p></div>
  <div><h3><em>04</em>Nuevos modelos de trabajo</h3><p>MINEsait dentro de Minsait: innovación colaborativa e intraemprendimiento. Más de 50 soluciones de transformación digital en cartera.</p></div>
  <div><h3><em>05</em>IA y adopción</h3><p>Uso diario de IA generativa y método propio: puertas de decisión, escala de autonomía, registro y derecho a parar. Riesgos de uso y normativa europea.</p></div>
  <div><h3><em>06</em>Procedimientos y control</h3><p>Definición, implantación y auditoría de procedimientos de oportunidades y proyectos. ITIL certificado, ISO 9001 y CMMi.</p></div>
</div></div>

<div class="sec"><div class="st">Experiencia</div>
<div class="job">
  <div class="ti">Senior Manager / Principal, Transformación Digital, Preventa y Proyectos</div>
  <div class="co"><span>Minsait (Indra), Madrid</span><span class="dt">Jun 2019 a hoy</span></div>
  <div class="fig"><div><b>+500 M€</b>en ofertas lideradas</div><div><b>≈50 %</b>de adjudicación en oportunidades clave</div><div><b>+30 M€</b>propuestas de mayor tamaño</div><div><b>+12</b>personas en equipos de oferta</div><div><b>400</b>personas en servicios ofertados</div></div>
  <div class="box"><div class="ti">Transformación digital de la GISS</div>
    <ul class="b"><li>Gerencia de Informática de la Seguridad Social: liderazgo de un programa de más de 300 profesionales.</li>
    <li>Modelo de gobierno entre ingeniería, arquitectura, producto, operaciones y la dirección del cliente, y acompañamiento a su comité de dirección en las decisiones de cada fase.</li></ul></div>
  <ul class="b">
    <li>Gobierno de plataformas, productos y ecosistemas tecnológicos; estrategias de transformación, modelos objetivo y hojas de ruta ejecutables en sector público y grandes entornos regulados.</li>
    <li><b>Nuevos modelos de trabajo.</b> Creación de MINEsait dentro de Minsait, un ecosistema de innovación colaborativa e intraemprendimiento que cambia cómo se organizan y colaboran los equipos.</li>
    <li><b>Innovación aplicada y bajo método.</b> La llevo a programas reales con criterios escritos, responsables y puertas de decisión, el enfoque que he formalizado en Synergós.</li>
  </ul>
</div></div>

<div class="sec"><div class="st">Emprendimiento</div>
  <div class="old"><div class="r"><span class="ti">Fundador, Synergós</span><span class="dt">2024 a hoy</span></div><p>Método propio para dirigir transformaciones con IA, con origen en MINEsait. Versión 1.5: comité de puertas integrado en el gobierno del programa, escala de autonomía de cuatro niveles e inventario de sistemas y riesgos.</p></div>
  <div class="old"><div class="r"><span class="ti">Cofundador, Hestía, your home!</span><span class="dt">Dic 2016 a hoy</span></div><p>Alojamiento turístico propio en Vera Playa, Almería, en marcha desde hace casi diez años: operación, comercialización y relación con clientes.</p></div>
</div>
</div>
<div class="foot"><span>Alejandro Berruezo Márquez · aberruezo@gmail.com · linkedin.com/in/alejandro-berruezo</span><span>Página 1 de 2</span></div>
</div>

<div class="page">
<div class="top2"><span><b>Alejandro Berruezo Márquez</b> · Adopción de IA, transformación digital y gobierno de programas</span><span>Madrid · +34 620 316 370</span></div>
<div class="met">
  <div class="mt">
    <img src="data:image/svg+xml;base64,__LOGO__" alt="Synergós">
    <div><div class="k">Método Synergós</div><div class="q">Crecer <i>con un orden.</i></div></div>
  </div>
  <p>Así adopto la IA en una organización: el método que he creado para dirigir transformaciones con IA. Tres elementos pesan lo mismo y avanzan en una secuencia pensada, y si la tecnología se adelanta, la transformación se rompe sin que nadie lo note.</p>
  <div class="pil">
    <div class="c1"><h4>Conocimiento</h4><p>Lo que se sabe y lo que nadie escribió: se mapea en el diagnóstico.</p></div>
    <div class="c2"><h4>Personas</h4><p>Quién hace el trabajo y cómo cambia, antes de elegir la herramienta.</p></div>
    <div class="c3"><h4>Tecnología</h4><p>La IA donde el diagnóstico lo indica, con responsable, reglas, registro y derecho a parar.</p></div>
  </div>
  <div class="flow">
    <div class="ph"><i>1</i><b>Diagnóstico</b><span>qué problema real y por qué</span></div><div class="gate"></div>
    <div class="ph"><i>2</i><b>Diseño</b><span>qué se cambia y con qué</span></div><div class="gate"></div>
    <div class="ph"><i>3</i><b>Piloto</b><span>probar en pequeño con gente real</span></div><div class="gate"></div>
    <div class="ph"><i>4</i><b>Escala</b><span>extender lo que funciona</span></div><div class="gate"></div>
    <div class="ph"><i>5</i><b>Sostenimiento</b><span>que siga cuando el equipo se vaya</span></div>
  </div>
  <div class="gcap">Entre fase y fase, una puerta de decisión: pasar, ajustar o retirar.</div>
  <div class="stripe"><i style="background:#7CC090"></i><i style="background:#B5512A"></i><i style="background:#C89A2A"></i></div>
</div>
<div class="body">

<div class="sec" style="margin-top:3.2mm"><div class="st">Antes de Minsait</div>
  <div class="job" style="margin-bottom:2.4mm"><div class="old"><div class="r"><span class="ti">Senior Manager y Presales Manager</span><span class="dt">Sep 2018 a may 2019</span></div><p style="font-style:italic;color:var(--mute)">Enzyme Advising Group, Madrid</p></div>
    <div class="fig" style="margin-top:0"><div><b>≈10</b>personas en la oficina de Madrid</div><div><b>≈25</b>oportunidades en cartera</div><div><b>0,8 a 0,9 M€</b>de volumen total aproximado</div></div>
    <ul class="b"><li>Puesta en marcha de la oficina de Madrid, con soporte de servicios desde Barcelona: preventa, desarrollo de negocio y cuentas estratégicas.</li></ul></div>
  <div class="job" style="margin-bottom:2.4mm"><div class="old"><div class="r"><span class="ti">Presales, Alliances &amp; Offering Director</span><span class="dt">May 2012 a feb 2017</span></div><p style="font-style:italic;color:var(--mute)">Getronics, Madrid</p></div>
    <div class="fig" style="margin-top:0"><div><b>25</b>personas a cargo</div><div><b>3.800</b>oportunidades al año</div><div><b>+400 M€</b>de volumen</div><div><b>11 a 19 %</b>tasa de éxito</div><div><b>-20 %</b>coste del área en 3 años</div></div>
    <ul class="b"><li>Dirección del área de preventa, desarrollo de negocio y consultoría.</li>
    <li>Alianzas, casi inexistentes hasta entonces: más de 30 partners al año con planes conjuntos y seguimiento de compromisos, cerca de un 12 % más de oportunidades.</li>
    <li>Cartera de más de 50 soluciones de transformación digital, con un 8 % más de oportunidades al año. Integración de equipos y procesos.</li></ul></div>
  <div class="old"><div class="r"><span class="ti">Presales &amp; Bid Director</span><span class="dt">Dic 2010 a may 2012</span></div><p>Getronics. Preventa nacional con foco en Administración Pública. Definición, implantación y auditoría de los procedimientos de gestión de oportunidades.</p></div>
  <div class="old"><div class="r"><span class="ti">Presales Manager</span><span class="dt">Jun 2006 a nov 2010</span></div><p>Getronics (antes Thales). Coordinación de la preventa técnica; definición, puesta en marcha y auditoría de procedimientos de oportunidades y proyectos.</p></div>
  <div class="old"><div class="r"><span class="ti">Presales Engineer, Consultant y Project Manager</span><span class="dt">Feb 1998 a may 2006</span></div><p>Nexus IT y después Business Integration (BT). Soluciones, estimación y gestión de proyectos; planes de calidad, manuales operativos y transición de servicios.</p></div>
  <div class="old"><div class="r"><span class="ti">Programador</span><span class="dt">1996 a 1998</span></div><p>Software AG (Natural y Adabas, para Telefónica) y Thales (en la GISS, el organismo que gobierno desde 2019).</p></div>
</div>


<div class="sec"><div class="st">Formación y competencias</div><div class="cols3">
  <div><h4>Formación</h4><ul><li>Ingeniero Superior en Informática, Universidad Autónoma de Madrid, 1996</li><li>Advanced Management Program y Programa Directivo, IE Business School, 2017</li><li>Máster en Big Data y Business Analytics, MSMK, 2018</li><li>Excelencia operativa, BTS, 2025</li></ul></div>
  <div><h4>Certificaciones e idiomas</h4><ul><li>Certified Scrum Master, 2018</li><li>Design Thinking Professional, 2024</li><li>ITIL (EXIN), 2008</li><li>Castellano nativo; inglés B2, First Certificate de la Universidad de Edimburgo</li></ul></div>
  <div><h4>Sectores y tecnología</h4><div class="chips"><span>Administración Pública</span><span>Seguridad Social</span><span>Banca privada</span><span>Industria</span><span>Sanidad y servicios</span><span>Retail</span></div><p>Cloud, APIs, DevOps, big data, Scrum y Lean, IA generativa, ITIL, ISO 9001 y CMMi.</p></div>
</div></div>

<div class="sec"><div class="st">Competencias clave</div>
<p class="kw">Transformación digital (digital transformation); adopción y gobierno de la IA (AI adoption, AI governance); gobierno de programas y de tecnología; modelo operativo; preventa y desarrollo de negocio (presales, bid management); alianzas y ecosistemas (partner management); innovación aplicada; gestión del cambio; casos de negocio y medición del valor; ITIL, ISO 9001, CMMi; Scrum, Design Thinking.</p></div>
</div>
<div class="foot"><span>Alejandro Berruezo Márquez · aberruezo@gmail.com · linkedin.com/in/alejandro-berruezo</span><span>Página 2 de 2</span></div>
</div>
</body></html>'''
import base64 as _b
_LOGO=_b.b64encode(open('../../imagenes/logo-synergos-dark.svg','rb').read()).decode()
open('cv-evolve.tpl.html', 'w', encoding='utf-8').write(HTML.replace('__CSS__', CSS).replace('__LOGO__', _LOGO))
