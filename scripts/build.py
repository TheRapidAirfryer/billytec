import os, html
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

NAV = [('index.html', 'Inicio'), ('nosotros.html', 'Nosotros'), ('servicios.html', 'Servicios'),
       ('mecanizado.html', 'Mecanizado y CNC'), ('proyectos.html', 'Proyectos')]

TEL1, TEL2 = '3146-1119', '9655-6380'
MAIL1, MAIL2 = 'ventasbillytec@hotmail.com', 'ventas@billytechn.com'
ADDR = 'Colonia Smith, 10 calle, 8 avenida, N.° 967 N.E., San Pedro Sula, Cortés, Honduras'
MAP = 'https://www.google.com/maps/search/?api=1&query=Colonia+Smith+10+calle+8+avenida+San+Pedro+Sula+Honduras'


def tel(n):
    return f'<a href="tel:+504{n.replace("-", "")}">{n}</a>'


def page(fn, title, desc, body):
    links = ''.join(f'<a href="{h}"{" aria-current=page" if h == fn else ""}>{t}</a>' for h, t in NAV)
    doc = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="Sitio web de Billytec, taller de servicios técnicos de mantenimiento industrial en San Pedro Sula: mecanizado, piezas CNC, estructuras en hierro y acero inoxidable. Sitio de varias páginas con menú, portada azul con fotos de trabajos, servicios, galería de proyectos y contacto.">
<meta name="description" content="{html.escape(desc)}">
<link rel="icon" href="img/icono.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@500;700&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css">
</head>
<body>
<header><div class="in">
<a class="logo" href="index.html"><img src="img/logo.png" alt="Billytec" width="520" height="280"></a>
<button id="menu" aria-label="Menú" aria-expanded="false" aria-controls="nav"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M3 6h18M3 12h18M3 18h18"/></svg></button>
<nav id="nav">{links}<a class="btn" href="contacto.html"{" aria-current=page" if fn == "contacto.html" else ""}>Cotizar</a></nav>
</div></header>
<main>
{body}
</main>
<footer><div class="in">
<div>
<a class="flogo" href="index.html"><img src="img/logo.png" alt="Billytec" width="520" height="280"></a>
<p>Servicios técnicos de mantenimiento industrial. Soluciones técnicas y mecánicas desde 2020, con mano de obra 100% hondureña.</p>
</div>
<div><h3>Páginas</h3><ul>{''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV + [('contacto.html', 'Contacto')])}</ul></div>
<div><h3>Contacto</h3><ul>
<li>Celular: {tel(TEL1)}</li><li>Oficina: {tel(TEL2)}</li>
<li><a href="mailto:{MAIL1}">{MAIL1}</a></li><li><a href="mailto:{MAIL2}">{MAIL2}</a></li>
<li>Colonia Smith, San Pedro Sula, Cortés</li></ul></div>
<div class="base"><span>© Billytec. Todos los derechos reservados.</span><span>RTN 05051994006518</span></div>
</div></footer>
<script src="js/site.js"></script>
</body>
</html>
'''
    open(os.path.join(OUT, fn), 'w', encoding='utf-8').write(doc)


def pagehead(crumb, h1, lead):
    return f'''<section class="band ph"><div class="in">
<div class="crumb"><a href="index.html">Inicio</a> / {crumb}</div>
<h1>{h1}</h1>
<p class="lead">{lead}</p>
</div></section>'''


CTA = f'''<section class="band cta"><div class="in">
<div><h2>¿Tiene un proyecto o una pieza que fabricar?</h2><p>Cuéntenos qué necesita y le preparamos una cotización a su medida.</p></div>
<div class="acts" style="margin:0"><a class="btn w" href="contacto.html">Solicitar cotización</a><a class="btn o" href="tel:+50431461119">Llamar al {TEL1}</a></div>
</div></section>'''

IC = {
 'shield': '<path d="M20 4l13 5v9c0 8.5-5.6 14.6-13 18-7.4-3.4-13-9.5-13-18V9z"/><path d="M14 20l4.5 4.5L27 16"/>',
 'scale': '<path d="M6 30h28M10 30V18M20 30V10M30 30V14"/><circle cx="10" cy="14" r="3"/><circle cx="20" cy="6" r="3"/><circle cx="30" cy="10" r="3"/>',
 'flag': '<path d="M8 36V5M8 6h22l-4 7 4 7H8"/>',
}


def icon(k):
    return f'<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IC[k]}</svg>'


WHY = f'''<div class="why">
<div>{icon('shield')}<h3>Somos confiables</h3><p>Ofrecemos siempre la mejor calidad y trabajos garantizados para nuestros clientes, porque todo lo hacemos con dedicación y empeño.</p></div>
<div>{icon('scale')}<h3>Somos accesibles</h3><p>Nos adaptamos a cualquier situación, entorno o proyecto, y trabajamos a pequeña o gran escala. Valoramos el contacto directo y damos un trato especial a cada cliente.</p></div>
<div>{icon('flag')}<h3>Más de 5 años de experiencia</h3><p>Ofreciendo siempre la mejor calidad, como empresa con mano de obra 100% hondureña.</p></div>
</div>'''

# ---------- servicios (datos) ----------
SERVICES = [
 ('mantenimiento', 'Mantenimiento industrial', 'mec-eje',
  'Servicios de mantenimiento de equipos industriales y técnicos para mantenimiento como servicio tercerizado, para que su planta siga produciendo.',
  ['Mantenimiento de equipos industriales', 'Técnicos para mantenimiento (servicio tercerizado)', 'Trabajos en prensa hidráulica']),
 ('mecanizado', 'Mecanizado industrial', 'mec-mandril',
  'Fabricación de piezas industriales en torno y fresadora. Garantizamos un mecanizado industrial eficaz, a la medida de su equipo.',
  ['Servicio de torno y fresado convencional', 'Fabricación de piezas industriales', 'Reparación y reproducción de piezas dañadas']),
 ('cnc', 'Fabricación de piezas en CNC', 'piezas-cnc',
  'Piezas precisas y repetibles en maquinaria CNC: engranajes, tornillos, moldes, llaves, rodillos y más, en metal o plástico.',
  ['Engranajes, tornillos y rodillos', 'Moldes y llaves', 'Plástico, aluminio, duraluminio y aceros']),
 ('hierro', 'Estructuras metálicas en hierro', 'escalera-azul',
  'Elaboración de estructuras metálicas en hierro negro: escaleras, plataformas, barandas y estructuras para plantas e instalaciones.',
  ['Escaleras industriales y de gato', 'Plataformas y barandas', 'Estructuras a la medida']),
 ('inox', 'Estructuras en acero inoxidable', 'inox-mesa',
  'Trabajos en acero inoxidable para la industria: mesas, gabinetes, carros, bandejas, escaleras y estructuras de proceso.',
  ['Mesas, gabinetes y estantes', 'Carros y bandejas', 'Escaleras y plataformas']),
 ('portones', 'Puertas, portones, verjas y pérgolas', None,
  'Fabricación de puertas, portones, verjas y pérgolas con diseños cortados en CNC, para negocios y residencias.',
  ['Puertas y portones', 'Verjas', 'Pérgolas']),
 ('hogar', 'Productos para el hogar', None,
  'Mesas, sillas, bancas y más, con diseños elaborados en CNC, en variedad de diseños y colores, personalizados de acuerdo a sus necesidades.',
  ['Mesas', 'Sillas y bancas', 'Diseños personalizados']),
 ('soldadura', 'Soldadura', 'estructura-taller-2',
  'Soldadura en hierro, TIG y aluminio, tanto para fabricación nueva como para reparación.',
  ['Soldadura en hierro', 'Soldadura TIG', 'Soldadura en aluminio']),
]

LATHE = ['Trabajos en prensa hidráulica', 'Afilado de cuchillas', 'Fabricación de poleas de hierro y aluminio',
         'Fabricación de bujes de bronce y polietileno', 'Cambio de balinera en flecha',
         'Cambio de balinera en muñones delanteros', 'Cambio de eje delantero y king pins de carros y camiones',
         'Rectificado de discos de frenos', 'Rectificado de puntas de eje, rellenado en hierro',
         'Rectificado de ejes, rellenado en acero', 'Rectificado de tambores', 'Rectificado de culatas en general']

# ---------- galería ----------
GAL = [
 ('hierro', 'escaleras-azules', 'Escaleras industriales en hierro'),
 ('inox', 'escalera-inox-planta', 'Escalera en acero inoxidable en planta de producción'),
 ('mec', 'ejes-engrane', 'Ejes con engranaje mecanizados'),
 ('inox', 'inox-gabinetes', 'Gabinetes en acero inoxidable'),
 ('hierro', 'escalera-amarilla', 'Escalera de gato con protección'),
 ('mec', 'pieza-quebrada', 'Pieza quebrada y pieza fabricada que ensambla a la perfección'),
 ('inox', 'inox-mesa', 'Mesa de trabajo en acero inoxidable'),
 ('hierro', 'plataforma-azul', 'Plataforma y escalera en hierro'),
 ('mec', 'polea', 'Fabricación de polea: trabajo solicitado y trabajo final'),
 ('inox', 'inox-transportador', 'Estructura en acero inoxidable para línea de proceso'),
 ('hierro', 'estructura-taller', 'Estructura metálica en fabricación'),
 ('mec', 'boquillas', 'Boquillas de acero para fundición de plástico'),
 ('inox', 'inox-mesa-bandejas', 'Mesa con bandejas en acero inoxidable'),
 ('hierro', 'escalera-gato', 'Escalera de gato en hierro'),
 ('mec', 'placa-carburador', 'Placa de duraluminio para carburador'),
 ('inox', 'inox-estantes', 'Estantes en acero inoxidable'),
 ('otros', 'fab-ventilador', 'Estructura para ventilador industrial'),
 ('mec', 'platillos', 'Platillos de acero inoxidable para el sector maquilero'),
 ('inox', 'inox-carro', 'Carro en acero inoxidable'),
 ('otros', 'restaurado', 'Trabajo restaurado: antes y después'),
 ('hierro', 'escalera-inox', 'Escalera con barandas'),
 ('mec', 'piezas-dentadas', 'Piezas dentadas mecanizadas'),
 ('inox', 'inox-bandeja', 'Bandeja en acero inoxidable'),
 ('otros', 'fab-azul', 'Piezas fabricadas en lámina'),
 ('mec', 'brazos', 'Brazos mecanizados'),
 ('inox', 'inox-tuberia', 'Estructura y tubería en acero inoxidable'),
 ('otros', 'moto-defensa', 'Defensa para motocicleta'),
 ('mec', 'brida', 'Brida mecanizada'),
 ('hierro', 'escalera-inox-2', 'Escalera de acceso'),
 ('otros', 'moto-respaldo', 'Respaldo para motocicleta'),
 ('inox', 'inox-gabinete-rejilla', 'Gabinete con rejilla en acero inoxidable'),
 ('otros', 'gabinete-metal', 'Mueble metálico'),
 ('mec', 'eje-engrane', 'Eje con engranaje'),
 ('inox', 'inox-plataforma', 'Plataforma en acero inoxidable'),
]
CATS = [('all', 'Todos'), ('hierro', 'Estructuras en hierro'), ('inox', 'Acero inoxidable'), ('mec', 'Mecanizado y CNC'), ('otros', 'Otros trabajos')]


def img(n, alt, extra=''):
    return f'<img src="img/{n}.jpg" alt="{html.escape(alt)}" loading="lazy"{extra}>'


# ---------- INICIO ----------
home_cards = ''.join(
    f'<a class="card" href="servicios.html#{k}">{img(p or "taller", t)}<div><h3>{t}</h3><p>{d}</p></div></a>'
    for k, t, p, d, _ in SERVICES if p)
strip = ''.join(img(n, a) for _, n, a in GAL[:6])
page('index.html', 'Billytec | Servicios técnicos de mantenimiento industrial',
     'Billytec: mantenimiento industrial, mecanizado, piezas en CNC y estructuras metálicas en hierro y acero inoxidable en San Pedro Sula, Honduras.',
     f'''<section class="band hero"><div class="in">
<div>
<h1>Soluciones técnicas y mecánicas para la industria</h1>
<p class="lead">Mantenimiento de equipos industriales, mecanizado, piezas en CNC y estructuras metálicas en hierro y acero inoxidable. Trabajos de calidad y garantizados, a pequeña o gran escala.</p>
<div class="acts"><a class="btn w" href="contacto.html">Solicitar cotización</a><a class="btn o" href="servicios.html">Ver servicios</a></div>
<div class="stats">
<div><b>+5 años</b><span>de experiencia</span></div>
<div><b>100%</b><span>mano de obra hondureña</span></div>
<div><b>2020</b><span>año de fundación</span></div>
<div><b>SPS</b><span>San Pedro Sula, Cortés</span></div>
</div>
</div>
<div class="mosaic">{img('escalera-inox-planta', 'Escalera en acero inoxidable instalada en planta', ' loading="eager"')}{img('mec-mandril', 'Pieza en el torno', ' loading="eager"')}{img('escaleras-azules', 'Escaleras industriales en hierro', ' loading="eager"')}</div>
</div></section>

<section class="band"><div class="in">
<h2>Lo que hacemos</h2>
<p class="lead">Atendemos a la empresa industrial, el comercio, los negocios, los emprendedores y las residencias, y fabricamos productos finales para el hogar.</p>
<div class="cards">{home_cards}</div>
<a class="more" href="servicios.html">Ver todos los servicios →</a>
</div></section>

<section class="band alt"><div class="in">
<h2>¿Por qué somos su mejor opción?</h2>
{WHY}
</div></section>

<section class="band"><div class="in">
<div class="split">
{img('taller', 'Taller de Billytec con tornos y fresadoras')}
<div>
<h2>Nuestro taller</h2>
<p class="lead">Contamos con torno, fresadora, maquinaria CNC y prensa hidráulica para mecanizar, reparar y fabricar piezas industriales.</p>
<p>Recibimos piezas quebradas o desgastadas y las reproducimos a la medida, o las diseñamos desde cero según su necesidad.</p>
<a class="btn" href="mecanizado.html">Conozca el mecanizado y CNC</a>
</div>
</div>
</div></section>

<section class="band alt"><div class="in">
<h2>Trabajos recientes</h2>
<p class="lead">Todos nuestros trabajos son de calidad y garantizados.</p>
<div class="strip">{strip}</div>
<a class="more" href="proyectos.html">Ver la galería de proyectos →</a>
</div></section>
{CTA}''')

# ---------- NOSOTROS ----------
VALS = [('Lealtad', 'Crear respeto y confiabilidad sobre los compromisos adquiridos.'),
        ('Respeto', 'Construir buenas relaciones personales, reconociendo el valor propio de cada individuo.'),
        ('Confianza', 'Fomentar seguridad a través de buenas actitudes, comportamientos y trabajos entregados.'),
        ('Cumplimiento', 'Comprometernos a cumplir con todos los acuerdos y especificaciones establecidas.'),
        ('Ética', 'Promover comportamientos morales y aceptables para mantener el interés humano y el equilibrio de la sociedad.')]
page('nosotros.html', 'Nosotros | Billytec',
     'Conozca a Billytec: empresa hondureña de servicios técnicos de mantenimiento industrial fundada en 2020.',
     pagehead('Nosotros', '¿Quiénes somos?',
              'Una empresa hondureña de servicios técnicos de mantenimiento industrial, que ofrece soluciones técnicas y mecánicas de la mejor calidad.') + f'''
<section class="band"><div class="in split top">
<div>
<h2>Nuestra historia</h2>
<p>Billytec nació para prestar servicios a equipos industriales. Nos constituimos como empresa el 20 de noviembre de 2020 e iniciamos operaciones en 2021.</p>
<p>Con el tiempo ampliamos nuestro rubro a la fabricación de piezas industriales, puertas, portones, verjas y pérgolas en diseños CNC, y a la fabricación de estructuras metálicas en hierro y acero inoxidable.</p>
<p>Nuestros servicios y trabajos están enfocados en la empresa industrial, el comercio, los negocios, los emprendedores, las residencias y en productos finales para el hogar.</p>
<p><strong>Gerente y propietario:</strong> Ing. Willian Noe López Castellanos</p>
</div>
{img('torno', 'Torno en el taller de Billytec')}
</div>
<div class="in"><div class="tl">
<div><b>Nov. 2020</b><p>Billytec se constituye como empresa de servicios a equipos industriales.</p></div>
<div><b>2021</b><p>Iniciamos operaciones.</p></div>
<div><b>Hoy</b><p>Fabricamos piezas en CNC y estructuras en hierro y acero inoxidable, además del mantenimiento industrial.</p></div>
</div></div></section>

<section class="band alt"><div class="in">
<div class="mv">
<div><h2>Misión</h2><p>Ofrecer soluciones técnicas y mecánicas de la mejor calidad en todos nuestros productos y servicios, diseñados de acuerdo a sus medidas y funcionales.</p></div>
<div><h2>Visión</h2><p>Proporcionar las mejores soluciones técnicas y mecánicas, creando en nuestros clientes seguridad y satisfacción, con una respuesta rápida a sus problemas.</p></div>
</div>
</div></section>

<section class="band"><div class="in">
<h2>Nuestros valores</h2>
<div class="vals">{''.join(f'<div><h3>{t}</h3><p>{d}</p></div>' for t, d in VALS)}</div>
</div></section>

<section class="band alt"><div class="in">
<h2>¿Por qué somos su mejor opción?</h2>
{WHY}
</div></section>
{CTA}''')

# ---------- SERVICIOS ----------
def svc_block(k, t, p, d, items):
    pic = img(p, t) if p else ''
    lst = '<ul class="ticks">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
    inner = f'<div><h2>{t}</h2><p class="lead">{d}</p>{lst}<div class="acts"><a class="btn" href="contacto.html">Cotizar este servicio</a></div></div>'
    if p:
        return f'<div class="svc" id="{k}"><div class="split">{pic}{inner}</div></div>'
    return f'<div class="svc" id="{k}">{inner}</div>'

# servicios sin foto juntos al final en dos columnas
with_p = [s for s in SERVICES if s[2]]
no_p = [s for s in SERVICES if not s[2]]
jump = ''.join(f'<a href="#{k}">{t}</a>' for k, t, *_ in SERVICES)
page('servicios.html', 'Servicios | Billytec',
     'Mantenimiento industrial, mecanizado, piezas CNC, estructuras en hierro y acero inoxidable, portones, soldadura y servicios de torno.',
     pagehead('Servicios', 'Nuestros servicios',
              'Desde el mantenimiento de su maquinaria hasta piezas, estructuras y muebles fabricados a la medida.') + f'''
<section class="band" style="padding-bottom:0"><div class="in"><div class="chips jump">{''.join(f'<span><a href="#{k}" style="text-decoration:none">{t}</a></span>' for k, t, *_ in SERVICES)}</div></div></section>
<section class="band" style="padding-top:0"><div class="in">
{''.join(svc_block(*s) for s in with_p)}
<div class="split top svc">{''.join(svc_block(*s) for s in no_p)}</div>
</div></section>
<section class="band alt" id="torno"><div class="in"><div class="lathe">
<h2>Servicios de torno y fresado convencional</h2>
<p style="color:#cfe0fa">Trabajos para la industria y también para carros y camiones.</p>
<ul>{''.join(f'<li>{x}</li>' for x in LATHE)}</ul>
</div></div></section>
{CTA}''')

# ---------- MECANIZADO Y CNC ----------
MACH = [('torno', 'Torno'), ('fresadora', 'Fresadora'), ('router-cnc', 'Router CNC'), ('torno-cnc', 'Torno CNC'), ('prensa', 'Prensa hidráulica')]
MATS = ['Plástico', 'Metales ferrosos y no ferrosos', 'Aluminio', 'Duraluminio', 'Acero 1018', 'Acero 1045', 'Acero 1252', 'Aceros inoxidables']
PARTS = ['Engranajes', 'Tornillos', 'Moldes', 'Llaves', 'Rodillos', 'Entre otros']
page('mecanizado.html', 'Mecanizado y CNC | Billytec',
     'Mecanizado industrial en torno, fresadora y CNC. Fabricamos engranajes, tornillos, moldes, llaves y rodillos en plástico, aluminio y aceros.',
     pagehead('Mecanizado y CNC', 'Mecanizado industrial y CNC',
              'Garantizamos un mecanizado industrial eficaz: reparamos, reproducimos y fabricamos piezas a la medida en torno, fresadora y CNC.') + f'''
<section class="band"><div class="in split">
<div>
<h2>¿Qué es un CNC y para qué sirve?</h2>
<p class="lead">Es una máquina herramienta que se utiliza para mecanizar piezas a alta revolución, mediante un router y un software de computadora que utiliza datos alfanuméricos.</p>
<p>El resultado son piezas precisas y repetibles, ideales para reponer componentes de maquinaria o fabricar series.</p>
<h3>Materiales que trabajamos</h3>
<div class="chips">{''.join(f'<span>{m}</span>' for m in MATS)}</div>
<h3>Piezas que fabricamos</h3>
<div class="chips">{''.join(f'<span>{m}</span>' for m in PARTS)}</div>
</div>
{img('engranes', 'Engranajes y piezas fabricadas en CNC')}
</div></section>

<section class="band alt"><div class="in">
<h2>Nuestra maquinaria</h2>
<p class="lead">En el área de mecanizado industrial trabajamos en fresadora y torno, convencionales y CNC.</p>
<div class="mach">{''.join(f'<figure>{img(n, t)}<figcaption>{t}</figcaption></figure>' for n, t in MACH)}</div>
</div></section>

<section class="band"><div class="in">
<h2>De la pieza quebrada a la solución</h2>
<p class="lead">Reproducimos piezas dañadas o descontinuadas para que su equipo vuelva a funcionar.</p>
<div class="ba">
<figure>{img('pieza-quebrada', 'Pieza quebrada y pieza fabricada')}<figcaption>Pieza quebrada y pieza fabricada: una solución que ensambla a la perfección.</figcaption></figure>
<figure>{img('polea', 'Fabricación de polea')}<figcaption>Fabricación de polea: trabajo solicitado y trabajo final.</figcaption></figure>
<figure>{img('boquillas', 'Boquillas de acero')}<figcaption>Boquillas de acero para fundición de plástico.</figcaption></figure>
</div>
</div></section>

<section class="band alt" id="torno"><div class="in"><div class="lathe">
<h2>Servicios de torno y fresado convencional</h2>
<ul>{''.join(f'<li>{x}</li>' for x in LATHE)}</ul>
</div></div></section>
{CTA}''')

# ---------- PROYECTOS ----------
gal = ''.join(f'<button data-c="{c}">{img(n, a)}<span>{a}</span></button>' for c, n, a in GAL)
page('proyectos.html', 'Proyectos | Billytec',
     'Galería de trabajos de Billytec: estructuras en hierro y acero inoxidable, piezas mecanizadas y CNC.',
     pagehead('Proyectos', 'Proyectos realizados',
              'Una muestra de nuestros trabajos. Todos nuestros trabajos son de calidad y garantizados.') + f'''
<section class="band"><div class="in">
<div class="filters">{''.join(f'<button data-c="{k}" aria-pressed="{str(k == "all").lower()}">{t}</button>' for k, t in CATS)}</div>
<div class="gal">{gal}</div>
</div></section>
<div id="lb" role="dialog" aria-modal="true" aria-label="Foto ampliada">
<figure><img id="lbi" alt=""><figcaption id="lbc"></figcaption></figure>
<button id="lbx" aria-label="Cerrar">×</button><button id="lbp" aria-label="Anterior">‹</button><button id="lbn" aria-label="Siguiente">›</button>
</div>
{CTA}''')

# ---------- CONTACTO ----------
opts = ''.join(f'<option>{t}</option>' for _, t, *_ in SERVICES) + '<option>Torno y fresado</option><option>Otro</option>'
page('contacto.html', 'Contacto | Billytec',
     'Contacte a Billytec en San Pedro Sula: celular 3146-1119, oficina 9655-6380, ventasbillytec@hotmail.com.',
     pagehead('Contacto', 'Hablemos de su proyecto',
              'Cuéntenos qué necesita: una pieza, una reparación, una estructura o un portón. Le respondemos con una cotización a su medida.') + f'''
<section class="band"><div class="in">
<div class="cinfo">
<div><h3>Celular</h3><p>{tel(TEL1)}</p></div>
<div><h3>Oficina</h3><p>{tel(TEL2)}</p></div>
<div><h3>Correo electrónico</h3><p><a href="mailto:{MAIL1}">{MAIL1}</a></p><p style="margin-top:6px"><a href="mailto:{MAIL2}">{MAIL2}</a></p></div>
<div><h3>Dirección</h3><p style="font-size:16px">{ADDR}</p><p style="margin-top:8px;font-size:15px"><a href="{MAP}" target="_blank" rel="noopener">Ver en Google Maps</a></p></div>
<div><h3>Horario de atención</h3><p class="pend" style="font-size:16px">Pendiente de confirmar</p></div>
</div>
</div></section>

<section class="band alt"><div class="in split top">
<div>
<h2>Solicite una cotización</h2>
<p class="lead">Complete el formulario y se abrirá su correo con el mensaje listo para enviar a Billytec.</p>
<p>Si prefiere, llámenos al {tel(TEL1)} o a la oficina al {tel(TEL2)}.</p>
<p><strong>Gerente y propietario:</strong> Ing. Willian Noe López Castellanos</p>
</div>
<form id="cf">
<div class="row2"><label>Nombre<input id="nombre" name="nombre" required autocomplete="name"></label>
<label>Teléfono<input id="telefono" name="telefono" type="tel" autocomplete="tel"></label></div>
<label>Correo electrónico<input id="correo" name="correo" type="email" autocomplete="email"></label>
<label>Servicio<select id="servicio" name="servicio">{opts}</select></label>
<label>Mensaje<textarea id="mensaje" name="mensaje" required placeholder="Describa la pieza o el trabajo, medidas y cantidad"></textarea></label>
<button class="btn" type="submit">Enviar solicitud</button>
<p class="note" id="fmsg" role="status"></p>
</form>
</div></section>''')
print('ok')
