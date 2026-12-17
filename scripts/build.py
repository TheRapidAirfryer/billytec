"""Genera las páginas HTML del sitio de Billytec.

Uso: python3 scripts/build.py
Edite los textos aquí y vuelva a ejecutar el script.
"""
import os
import html

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

NAV = [('index.html', 'Inicio'), ('nosotros.html', 'Nosotros'), ('servicios.html', 'Servicios'),
       ('mecanizado.html', 'Mecanizado y CNC'), ('proyectos.html', 'Proyectos'), ('contacto.html', 'Contacto')]

TEL1, TEL2 = '3146-1119', '9655-6380'
MAIL1, MAIL2 = 'ventasbillytec@hotmail.com', 'ventas@billytechn.com'
ADDR = 'Colonia Smith, 10 calle, 8 avenida, N.° 967 N.E., San Pedro Sula, Cortés, Honduras'
# Redes sociales: (nombre, enlace, ícono).
SOCIAL = [
    ('Instagram', 'https://www.instagram.com/billytec.hn/', 'ig'),
    ('Facebook', 'https://www.facebook.com/profile.php?id=61586225157748', 'fb'),
    ('TikTok', 'https://www.tiktok.com/@billytec.hn', 'tt'),
]
BRAND = {
    'fb': '<path d="M13.5 21v-7.5h2.6l.4-3h-3V8.6c0-.9.3-1.5 1.5-1.5H16.6V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.8 1.4-3.8 3.9v2.3H8v3h2.5V21z"/>',
    'tt': '<path d="M16.6 3h-3v12.2a2.7 2.7 0 1 1-2.7-2.7c.3 0 .6 0 .8.1V9.5a5.8 5.8 0 1 0 4.9 5.7V9a7 7 0 0 0 4.2 1.4V7.3A4.2 4.2 0 0 1 16.6 3z"/>',
    'ig': '<g fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/></g><circle cx="17.3" cy="6.7" r="1.2"/>',
}


def social(cls):
    return f'<div class="{cls}">' + ''.join(
        f'<a href="{u}" target="_blank" rel="noopener" aria-label="{n}" title="{n}"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{BRAND[k]}</svg></a>'
        for n, u, k in SOCIAL) + '</div>'


WA_NUM = '50431461119'  # WhatsApp (celular 3146-1119)


def wa(text='Hola Billytec, quisiera solicitar una cotización.'):
    from urllib.parse import quote
    return f'https://wa.me/{WA_NUM}?text={quote(text)}'


WA_ATTR = 'target="_blank" rel="noopener"'
WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg>'

MAP = 'https://www.google.com/maps/search/?api=1&query=Colonia+Smith+10+calle+8+avenida+San+Pedro+Sula+Honduras'

# Íconos de línea (24x24)
IC = {
    'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    'pin': '<path d="M12 21s-7-6.2-7-12a7 7 0 0 1 14 0c0 5.8-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/>',
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
    'wrench': '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
    'gear': '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
    'cnc': '<rect x="3" y="17" width="18" height="4" rx="1"/><path d="M5 17V4h14v13M10 4v6h4V4M12 10v3"/><path d="M8 17l2-3h4l2 3"/>',
    'beam': '<path d="M3 5h18M3 19h18M12 5v14M6 5l6 7 6-7M6 19l6-7 6 7"/>',
    'cabinet': '<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M12 3v18M10 9v2M14 9v2M4 21v1M20 21v1"/>',
    'gate': '<path d="M3 21V5M21 21V5M3 8h18M3 21h18M12 8v13"/><circle cx="7.5" cy="14" r="2.5"/><circle cx="16.5" cy="14" r="2.5"/>',
    'chair': '<path d="M7 3v18M7 12h10v9M7 12l1-9h8l1 9"/>',
    'weld': '<path d="M4 20l8-8M12 12l2.5-2.5 2.5 2.5L14.5 14.5zM17 4l1 2.5M21 6l-2.5.5M18.5 1.5v2.5M3 22h11"/>',
    'shield': '<path d="M12 3l8 3v6c0 5-3.4 8.6-8 10-4.6-1.4-8-5-8-10V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    'hand': '<path d="M3 12l4-4 4 2 3-2 7 5-4 4-3-2-2 2-3-1-2 1z"/><path d="M11 10l3 3"/>',
    'flag': '<path d="M5 22V3M5 4h13l-3 4.5L18 13H5"/>',
    'chat': '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>',
    'ruler': '<path d="M3 17L17 3l4 4L7 21z"/><path d="M7 13l2 2M10 10l2 2M13 7l2 2"/>',
    'tools': '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
    'check': '<circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.7 2.7L16 9.8"/>',
    'factory': '<path d="M3 21V10l6 4V10l6 4V5h4v16z"/><path d="M7 17h2M12 17h2"/>',
    'store': '<path d="M4 10v11h16V10M3 5h18l-1 5H4z"/><path d="M10 21v-6h4v6"/>',
    'briefcase': '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V4h6v3M3 13h18"/>',
    'bulb': '<path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/>',
    'house': '<path d="M3 11l9-7 9 7M5 9.5V21h14V9.5"/><path d="M10 21v-6h4v6"/>',
    'sofa': '<path d="M4 11V8a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v3"/><path d="M2 13a2 2 0 0 1 4 0v2h12v-2a2 2 0 0 1 4 0v5H2z"/><path d="M5 18v2M19 18v2"/>',
    'menu': '<path d="M3 6h18M3 12h18M3 18h18"/>',
}


def icon(k, w=2):
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IC[k]}</svg>')


def tel(n):
    return f'<a href="tel:+504{n.replace("-", "")}">{n}</a>'


def img(n, alt, eager=False):
    return f'<img src="img/{n}.jpg" alt="{html.escape(alt)}"{"" if eager else " loading=\"lazy\""}>'


def page(fn, title, desc, body):
    links = ''.join(f'<a href="{h}"{" aria-current=page" if h == fn else ""}>{t}</a>'
                    for h, t in NAV)
    cur = ' aria-current=page' if fn == 'contacto.html' else ''
    doc = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="Sitio web de Billytec, taller de servicios técnicos de mantenimiento industrial en San Pedro Sula: mecanizado, piezas CNC, estructuras en hierro y acero inoxidable. Sitio corporativo de varias páginas con portada de foto a pantalla completa, servicios, proceso de trabajo, galería de proyectos y contacto.">
<meta name="description" content="{html.escape(desc)}">
<link rel="icon" href="img/icono.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow:wght@600;700&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css">
</head>
<body>
<header><div class="in">
<a class="logo" href="index.html"><img src="img/logo.png" alt="Billytec" width="520" height="280"></a>
<button id="menu" aria-label="Menú" aria-expanded="false" aria-controls="nav">{icon('menu', 2.2)}</button>
<nav id="nav">{links}<a class="btn" href="{wa()}" {WA_ATTR}>{WA_SVG}Solicitar cotización</a></nav>
</div></header>
<main>
{body}
</main>
<footer><div class="in">
<div>
<a class="flogo" href="index.html"><img src="img/logo.png" alt="Billytec" width="520" height="280"></a>
<p>Servicios técnicos de mantenimiento industrial. Soluciones técnicas y mecánicas desde 2020, con mano de obra 100% hondureña.</p>
<h3 style="margin:22px 0 12px">Síganos</h3>
{social('soc big')}
</div>
<div><h3>Páginas</h3><ul>{''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul></div>
<div><h3>Contacto</h3><ul>
<li>Celular: {tel(TEL1)}</li><li>Oficina: {tel(TEL2)}</li>
<li><a href="mailto:{MAIL1}">{MAIL1}</a></li><li><a href="mailto:{MAIL2}">{MAIL2}</a></li>
<li>{ADDR}</li></ul></div>
<div class="base"><span>© Billytec. Todos los derechos reservados.</span><span>San Pedro Sula, Honduras</span></div>
</div></footer>
<script src="js/site.js"></script>
</body>
</html>
'''
    with open(os.path.join(OUT, fn), 'w', encoding='utf-8') as f:
        f.write(doc)


def pagehead(photo, crumb, h1, lead):
    return f'''<section class="band ph" style="background-image:url(img/{photo}.jpg)"><div class="in">
<div class="crumb"><a href="index.html">Inicio</a> / {crumb}</div>
<h1>{h1}</h1>
<p class="lead">{lead}</p>
</div></section>'''


CTA = f'''<section class="band cta"><div class="in">
<div><h2>¿Tiene un proyecto o una pieza que fabricar?</h2><p>Cuéntenos qué necesita y le preparamos una cotización a su medida.</p></div>
<div class="acts"><a class="btn w" href="{wa()}" {WA_ATTR}>{WA_SVG}Solicitar cotización</a><a class="btn o" href="tel:+50431461119">{icon('phone')}{TEL1}</a></div>
</div></section>'''

WHY = f'''<div class="why">
<div><span class="ico">{icon('shield')}</span><h3>Somos confiables</h3><p>Ofrecemos siempre la mejor calidad y trabajos garantizados para nuestros clientes, porque todo lo hacemos con dedicación y empeño.</p></div>
<div><span class="ico">{icon('hand')}</span><h3>Somos accesibles</h3><p>Nos adaptamos a cualquier situación, entorno o proyecto, y trabajamos a pequeña o gran escala. Valoramos el contacto directo y damos un trato especial a cada cliente.</p></div>
<div><span class="ico">{icon('flag')}</span><h3>Más de 5 años de experiencia</h3><p>Ofreciendo siempre la mejor calidad, como empresa con mano de obra 100% hondureña.</p></div>
</div>'''

# ---------- servicios ----------
# (id, título, foto o None, ícono, descripción, puntos)
SERVICES = [
    ('mantenimiento', 'Mantenimiento industrial', 'mec-eje', 'wrench',
     'Servicios de mantenimiento de equipos industriales y técnicos para mantenimiento como servicio tercerizado, para que su planta siga produciendo.',
     ['Mantenimiento de equipos industriales', 'Técnicos para mantenimiento (servicio tercerizado)', 'Trabajos en prensa hidráulica']),
    ('mecanizado', 'Mecanizado industrial', 'mec-mandril', 'gear',
     'Fabricación de piezas industriales en torno y fresadora. Garantizamos un mecanizado industrial eficaz, a la medida de su equipo.',
     ['Servicio de torno y fresado convencional', 'Fabricación de piezas industriales', 'Reproducción de piezas dañadas']),
    ('cnc', 'Piezas en CNC', 'piezas-cnc', 'cnc',
     'Piezas precisas y repetibles en maquinaria CNC: engranajes, tornillos, moldes, llaves, rodillos y más, en metal o plástico.',
     ['Engranajes, tornillos y rodillos', 'Moldes y llaves', 'Plástico, aluminio, duraluminio y aceros']),
    ('hierro', 'Estructuras en hierro', 'escaleras-azules', 'beam',
     'Elaboración de estructuras metálicas en hierro negro: escaleras, plataformas, barandas y estructuras para plantas e instalaciones.',
     ['Escaleras industriales y de gato', 'Plataformas y barandas', 'Estructuras a la medida']),
    ('inox', 'Acero inoxidable', 'inox-gabinetes', 'cabinet',
     'Trabajos en acero inoxidable para la industria: mesas, gabinetes, carros, bandejas, escaleras y estructuras de proceso.',
     ['Mesas, gabinetes y estantes', 'Carros y bandejas', 'Escaleras y plataformas']),
    ('soldadura', 'Soldadura', 'estructura-taller-2', 'weld',
     'Soldadura en hierro, TIG y aluminio, tanto para fabricación nueva como para reparación.',
     ['Soldadura en hierro', 'Soldadura TIG', 'Soldadura en aluminio']),
    ('portones', 'Puertas, portones, verjas y pérgolas', None, 'gate',
     'Fabricación de puertas, portones, verjas y pérgolas con diseños cortados en CNC, para negocios y residencias.',
     ['Puertas y portones', 'Verjas', 'Pérgolas']),
    ('hogar', 'Productos para el hogar', None, 'chair',
     'Mesas, sillas, bancas y más, con diseños elaborados en CNC, en variedad de diseños y colores, personalizados según sus necesidades.',
     ['Mesas', 'Sillas y bancas', 'Diseños personalizados']),
]

LATHE = ['Trabajos en prensa hidráulica', 'Afilado de cuchillas', 'Fabricación de poleas de hierro y aluminio',
         'Fabricación de bujes de bronce y polietileno', 'Cambio de balinera en flecha',
         'Cambio de balinera en muñones delanteros', 'Cambio de eje delantero y king pins de carros y camiones',
         'Rectificado de discos de frenos', 'Rectificado de puntas de eje, rellenado en hierro',
         'Rectificado de ejes, rellenado en acero', 'Rectificado de tambores', 'Rectificado de culatas en general']

LATHE_BOX = f'''<div class="lathe">
<h2>Servicios de torno y fresado convencional</h2>
<p class="lead">Trabajos para la industria y también para carros y camiones.</p>
<ul>{''.join(f'<li>{x}</li>' for x in LATHE)}</ul>
</div>'''

STEPS = [('chat', 'Contáctenos', 'Llámenos o escríbanos con lo que necesita: una pieza, una reparación o un proyecto.'),
         ('ruler', 'Evaluamos y cotizamos', 'Revisamos medidas, materiales y alcance, y le damos una cotización a su medida.'),
         ('tools', 'Fabricamos o reparamos', 'Trabajamos con dedicación y empeño en nuestro taller o en sus instalaciones.'),
         ('check', 'Entregamos con garantía', 'Cumplimos lo acordado. Todos nuestros trabajos son de calidad y garantizados.')]

SECTORS = [('factory', 'Industria'), ('store', 'Comercio'), ('briefcase', 'Negocios'),
           ('bulb', 'Emprendedores'), ('house', 'Residencias'), ('sofa', 'Hogar')]

# ---------- galería ----------
GAL = [
    ('hierro', 'escaleras-azules', 'Escaleras industriales en hierro'),
    ('inox', 'escalera-inox-planta', 'Escalera en acero inoxidable en planta de producción'),
    ('mec', 'eje-mecanizado', 'Eje con engranaje mecanizado'),
    ('inox', 'inox-gabinetes', 'Gabinetes en acero inoxidable'),
    ('hierro', 'escalera-amarilla', 'Escalera de gato con protección'),
    ('mec', 'mec-mandril', 'Pieza en el torno'),
    ('inox', 'inox-mesa', 'Mesa de trabajo en acero inoxidable'),
    ('hierro', 'plataforma-azul', 'Plataforma y escalera en hierro'),
    ('mec', 'placa-carburador', 'Placa de duraluminio para carburador'),
    ('inox', 'inox-transportador', 'Estructura en acero inoxidable para línea de proceso'),
    ('hierro', 'estructura-taller', 'Estructura metálica en fabricación'),
    ('mec', 'platillos', 'Platillos de acero inoxidable para el sector maquilero'),
    ('inox', 'inox-mesa-bandejas', 'Mesa con bandejas en acero inoxidable'),
    ('hierro', 'escalera-gato', 'Escalera de gato en hierro'),
    ('mec', 'piezas-dentadas', 'Piezas dentadas mecanizadas'),
    ('inox', 'inox-estantes', 'Estantes en acero inoxidable'),
    ('otros', 'fab-ventilador', 'Estructura para ventilador industrial'),
    ('mec', 'mec-eje', 'Eje en mecanizado'),
    ('inox', 'inox-carro', 'Carro en acero inoxidable'),
    ('hierro', 'escalera-inox', 'Escalera con barandas'),
    ('mec', 'brazos', 'Brazos mecanizados'),
    ('inox', 'inox-bandeja', 'Bandeja en acero inoxidable'),
    ('otros', 'fab-azul', 'Piezas fabricadas en lámina'),
    ('mec', 'brida', 'Brida mecanizada'),
    ('inox', 'inox-tuberia', 'Estructura y tubería en acero inoxidable'),
    ('otros', 'moto-defensa', 'Defensa para motocicleta'),
    ('hierro', 'escalera-inox-2', 'Escalera de acceso'),
    ('mec', 'engranes', 'Engranajes y piezas en CNC'),
    ('otros', 'moto-respaldo', 'Respaldo para motocicleta'),
    ('inox', 'inox-gabinete-rejilla', 'Gabinete con rejilla en acero inoxidable'),
    ('otros', 'gabinete-metal', 'Mueble metálico'),
    ('mec', 'eje-engrane', 'Eje con engranaje'),
    ('inox', 'inox-plataforma', 'Plataforma en acero inoxidable'),
    ('hierro', 'escalera-azul', 'Escalera en hierro para línea de producción'),
]
CATS = [('all', 'Todos'), ('hierro', 'Estructuras en hierro'), ('inox', 'Acero inoxidable'),
        ('mec', 'Mecanizado y CNC'), ('otros', 'Otros trabajos')]

# ================= INICIO =================
cards = ''.join(
    f'<a class="card" href="servicios.html#{k}"><div class="pic">{img(p, t)}<span class="ico">{icon(i, 1.8)}</span></div>'
    f'<div class="txt"><h3>{t}</h3><p>{d}</p><span class="link">Ver más {icon("arrow")}</span></div></a>'
    for k, t, p, i, d, _ in SERVICES if p)
strip_imgs = ['escalera-inox-planta', 'mec-mandril', 'inox-gabinetes', 'escalera-amarilla', 'inox-mesa-bandejas']
strip = ''.join(img(n, next(a for _, m, a in GAL if m == n)) for n in strip_imgs)

page('index.html', 'Billytec | Servicios técnicos de mantenimiento industrial',
     'Billytec: mantenimiento industrial, mecanizado, piezas en CNC y estructuras metálicas en hierro y acero inoxidable en San Pedro Sula, Honduras.',
     f'''<section class="band hero" style="background-image:url(img/hero-inicio.jpg)"><div class="in">
<span class="kicker">Servicios técnicos de mantenimiento industrial</span>
<h1>Soluciones técnicas y mecánicas para la industria</h1>
<p class="lead">Mantenimiento de equipos industriales, mecanizado, piezas en CNC y estructuras metálicas en hierro y acero inoxidable. Trabajos de calidad y garantizados, a pequeña o gran escala.</p>
<div class="acts"><a class="btn" href="{wa()}" {WA_ATTR}>{WA_SVG}Solicitar cotización</a><a class="btn o" href="servicios.html">Ver servicios</a></div>
</div></section>
<div class="stats"><div class="in">
<div><b>+5 años</b><span>de experiencia</span></div>
<div><b>100%</b><span>mano de obra hondureña</span></div>
<div><b>2020</b><span>año de fundación</span></div>
<div><b>A su medida</b><span>a pequeña o gran escala</span></div>
</div></div>

<section class="band"><div class="in">
<div class="head"><div><span class="kicker">Servicios</span><h2>Lo que hacemos</h2></div>
<p class="lead">Del mantenimiento de su maquinaria a piezas y estructuras fabricadas a la medida.</p></div>
<div class="cards">{cards}</div>
</div></section>

<section class="band alt"><div class="in split">
<div class="frame">{img('taller', 'Taller de Billytec con tornos y fresadoras')}<div class="badge"><b>+5</b><span>años de experiencia</span></div></div>
<div>
<span class="kicker">Nuestro taller</span>
<h2>Equipo propio para mecanizar, reparar y fabricar</h2>
<p class="lead">Contamos con torno, fresadora, maquinaria CNC y prensa hidráulica.</p>
<p>Recibimos piezas quebradas o desgastadas y las reproducimos a la medida, o las fabricamos desde cero según su necesidad.</p>
<ul class="ticks"><li>Torno y fresadora convencional</li><li>Router y torno CNC</li><li>Prensa hidráulica</li></ul>
<div class="acts"><a class="btn" href="mecanizado.html">Conozca el mecanizado y CNC</a></div>
</div>
</div></section>

<section class="band"><div class="in">
<div class="head"><div><span class="kicker">Por qué elegirnos</span><h2>¿Por qué somos su mejor opción?</h2></div></div>
{WHY}
</div></section>

<section class="band proc"><div class="in">
<div class="head"><div><span class="kicker">Cómo trabajamos</span><h2>Una respuesta rápida a sus problemas</h2></div></div>
<div class="steps">{''.join(f'<div><span class="dot">{icon(i)}</span><h3>{t}</h3><p>{d}</p></div>' for i, t, d in STEPS)}</div>
</div></section>

<section class="band alt"><div class="in">
<div class="head"><div><span class="kicker">Proyectos</span><h2>Trabajos recientes</h2></div>
<a class="link" href="proyectos.html">Ver todos los proyectos {icon('arrow')}</a></div>
<div class="strip">{strip}</div>
</div></section>

<section class="band"><div class="in">
<div class="head"><div><span class="kicker">Sectores</span><h2>A quién servimos</h2></div>
<p class="lead">Trabajamos a pequeña o gran escala, para empresas y para personas.</p></div>
<div class="sect">{''.join(f'<div>{icon(i, 1.6)}{t}</div>' for i, t in SECTORS)}</div>
</div></section>
{CTA}''')

# ================= NOSOTROS =================
VALS = [('Lealtad', 'Crear respeto y confiabilidad sobre los compromisos adquiridos.'),
        ('Respeto', 'Construir buenas relaciones personales, reconociendo el valor propio de cada individuo.'),
        ('Confianza', 'Fomentar seguridad a través de buenas actitudes, comportamientos y trabajos entregados.'),
        ('Cumplimiento', 'Comprometernos a cumplir con todos los acuerdos y especificaciones establecidas.'),
        ('Ética', 'Promover comportamientos morales y aceptables para mantener el interés humano y el equilibrio de la sociedad.')]
page('nosotros.html', 'Nosotros | Billytec',
     'Conozca a Billytec: empresa hondureña de servicios técnicos de mantenimiento industrial fundada en 2020.',
     pagehead('hero-nosotros', 'Nosotros', '¿Quiénes somos?',
              'Una empresa hondureña de servicios técnicos de mantenimiento industrial, que ofrece soluciones técnicas y mecánicas de la mejor calidad.') + f'''
<section class="band"><div class="in split">
<div>
<span class="kicker">Nuestra historia</span>
<h2>Del servicio a equipos industriales a la fabricación a la medida</h2>
<p>Billytec nació para prestar servicios a equipos industriales. Nos constituimos como empresa el 20 de noviembre de 2020 e iniciamos operaciones en 2021.</p>
<p>Con el tiempo ampliamos nuestro rubro a la fabricación de piezas industriales, puertas, portones, verjas y pérgolas en diseños CNC, y a la fabricación de estructuras metálicas en hierro y acero inoxidable.</p>
<p>Nuestros servicios están enfocados en la empresa industrial, el comercio, los negocios, los emprendedores, las residencias y en productos finales para el hogar.</p>
<div class="boss"><p>Gerente y propietario</p><b>Ing. Willian Noe López Castellanos</b></div>
</div>
<div class="frame">{img('torno', 'Torno en el taller de Billytec')}<div class="badge"><b>100%</b><span>mano de obra hondureña</span></div></div>
</div>
<div class="in"><div class="tl">
<div><b>Noviembre 2020</b><p>Billytec se constituye como empresa de servicios a equipos industriales.</p></div>
<div><b>2021</b><p>Iniciamos operaciones.</p></div>
<div><b>Hoy</b><p>Mantenimiento industrial, mecanizado, piezas en CNC y estructuras en hierro y acero inoxidable.</p></div>
</div></div></section>

<section class="band blue"><div class="in">
<div class="mv">
<div><h2>Misión</h2><p>Ofrecer soluciones técnicas y mecánicas de la mejor calidad en todos nuestros productos y servicios, diseñados de acuerdo a sus medidas y funcionales.</p></div>
<div><h2>Visión</h2><p>Proporcionar las mejores soluciones técnicas y mecánicas, creando en nuestros clientes seguridad y satisfacción, con una respuesta rápida a sus problemas.</p></div>
</div>
</div></section>

<section class="band"><div class="in">
<div class="head"><div><span class="kicker">Valores</span><h2>Lo que nos guía</h2></div></div>
<div class="vals">{''.join(f'<div><h3>{t}</h3><p>{d}</p></div>' for t, d in VALS)}</div>
</div></section>

<section class="band alt"><div class="in">
<div class="head"><div><span class="kicker">Por qué elegirnos</span><h2>¿Por qué somos su mejor opción?</h2></div></div>
{WHY}
</div></section>
{CTA}''')


# ================= SERVICIOS =================
def svc_block(k, t, p, i, d, items):
    lst = '<ul class="ticks">' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'
    return (f'<div class="svc" id="{k}"><div class="split"><div class="frame">{img(p, t)}</div>'
            f'<div><span class="kicker">Servicio</span><h2>{t}</h2><p class="lead">{d}</p>{lst}'
            f'<div class="acts"><a class="btn" href="{wa("Hola Billytec, quisiera una cotización de: " + t)}" {WA_ATTR}>{WA_SVG}Cotizar este servicio</a></div></div></div></div>')


def mini_block(k, t, p, i, d, items):
    return (f'<div class="mini" id="{k}"><span class="ico">{icon(i, 1.8)}</span><h3>{t}</h3><p>{d}</p>'
            f'<ul class="ticks">{"".join(f"<li>{x}</li>" for x in items)}</ul></div>')


with_p = [s for s in SERVICES if s[2]]
no_p = [s for s in SERVICES if not s[2]]
page('servicios.html', 'Servicios | Billytec',
     'Mantenimiento industrial, mecanizado, piezas CNC, estructuras en hierro y acero inoxidable, portones, soldadura y servicios de torno.',
     pagehead('hero-servicios', 'Servicios', 'Nuestros servicios',
              'Desde el mantenimiento de su maquinaria hasta piezas, estructuras y muebles fabricados a la medida.') + f'''
<section class="band" style="padding-bottom:0"><div class="in"><div class="chips">{''.join(f'<span><a href="#{k}">{t}</a></span>' for k, t, *_ in SERVICES)}<span><a href="#torno">Torno y fresado</a></span></div></div></section>
<section class="band" style="padding-top:8px"><div class="in">
{''.join(svc_block(*s) for s in with_p)}
</div></section>
<section class="band alt"><div class="in">
<div class="head"><div><span class="kicker">Diseños en CNC</span><h2>Para negocios y hogares</h2></div></div>
<div class="minis">{''.join(mini_block(*s) for s in no_p)}</div>
</div></section>
<section class="band blue" id="torno"><div class="in">{LATHE_BOX}</div></section>
{CTA}''')

# ================= MECANIZADO Y CNC =================
MACH = [('torno', 'Torno'), ('fresadora', 'Fresadora'), ('router-cnc', 'Router CNC'),
        ('torno-cnc', 'Torno CNC'), ('prensa', 'Prensa hidráulica')]
MATS = ['Plástico', 'Metales ferrosos y no ferrosos', 'Aluminio', 'Duraluminio', 'Acero 1018', 'Acero 1045',
        'Acero 1252', 'Aceros inoxidables']
PARTS = ['Engranajes', 'Tornillos', 'Moldes', 'Llaves', 'Rodillos', 'Entre otros']
page('mecanizado.html', 'Mecanizado y CNC | Billytec',
     'Mecanizado industrial en torno, fresadora y CNC. Fabricamos engranajes, tornillos, moldes, llaves y rodillos en plástico, aluminio y aceros.',
     pagehead('hero-mecanizado', 'Mecanizado y CNC', 'Mecanizado industrial y CNC',
              'Garantizamos un mecanizado industrial eficaz: reparamos, reproducimos y fabricamos piezas a la medida en torno, fresadora y CNC.') + f'''
<section class="band"><div class="in split">
<div>
<span class="kicker">Tecnología CNC</span>
<h2>¿Qué es un CNC y para qué sirve?</h2>
<p class="lead">Es una máquina herramienta que se utiliza para mecanizar piezas a alta revolución, mediante un router y un software de computadora que utiliza datos alfanuméricos.</p>
<p>El resultado son piezas precisas y repetibles, ideales para reponer componentes de maquinaria o fabricar series.</p>
<h3>Materiales que trabajamos</h3>
<div class="chips">{''.join(f'<span>{m}</span>' for m in MATS)}</div>
<h3>Piezas que fabricamos</h3>
<div class="chips" style="margin-bottom:0">{''.join(f'<span>{m}</span>' for m in PARTS)}</div>
</div>
<div class="frame">{img('engranes', 'Engranajes y piezas fabricadas en CNC')}</div>
</div></section>

<section class="band blue"><div class="in">
<div class="head"><div><span class="kicker">Maquinaria</span><h2>Nuestro equipo</h2></div>
<p class="lead">En el área de mecanizado industrial trabajamos en fresadora y torno, convencionales y CNC.</p></div>
<div class="mach">{''.join(f'<figure>{img(n, t)}<figcaption>{t}</figcaption></figure>' for n, t in MACH)}</div>
</div></section>

<section class="band"><div class="in">
<div class="head"><div><span class="kicker">Trabajos</span><h2>Piezas a la medida</h2></div>
<p class="lead">Reproducimos piezas dañadas o descontinuadas para que su equipo vuelva a funcionar.</p></div>
<div class="ba">
<figure>{img('eje-mecanizado', 'Eje con engranaje mecanizado')}<figcaption>Eje con engranaje mecanizado.</figcaption></figure>
<figure>{img('placa-carburador', 'Placa de duraluminio para carburador')}<figcaption>Placa de duraluminio para carburador.</figcaption></figure>
<figure>{img('platillos', 'Platillos de acero inoxidable')}<figcaption>Platillos de acero inoxidable para el sector maquilero.</figcaption></figure>
</div>
</div></section>

<section class="band blue" id="torno"><div class="in">{LATHE_BOX}</div></section>
{CTA}''')

# ================= PROYECTOS =================
gal = ''.join(f'<button data-c="{c}">{img(n, a)}<span>{a}</span></button>' for c, n, a in GAL)
page('proyectos.html', 'Proyectos | Billytec',
     'Galería de trabajos de Billytec: estructuras en hierro y acero inoxidable, piezas mecanizadas y CNC.',
     pagehead('hero-proyectos', 'Proyectos', 'Proyectos realizados',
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

# ================= CONTACTO =================
opts = ''.join(f'<option>{t}</option>' for _, t, *_ in SERVICES) + '<option>Torno y fresado</option><option>Otro</option>'
page('contacto.html', 'Contacto | Billytec',
     'Contacte a Billytec en San Pedro Sula: celular 3146-1119, oficina 9655-6380, ventasbillytec@hotmail.com.',
     pagehead('hero-contacto', 'Contacto', 'Hablemos de su proyecto',
              'Cuéntenos qué necesita: una pieza, una reparación, una estructura o un portón. Le respondemos con una cotización a su medida.') + f'''
<section class="band"><div class="in">
<div class="cinfo">
<div><span class="ico">{icon('phone')}</span><h3>Teléfonos</h3><p>Celular: {tel(TEL1)}</p><p>Oficina: {tel(TEL2)}</p></div>
<div><span class="ico">{icon('mail')}</span><h3>Correo</h3><p><a href="mailto:{MAIL1}">{MAIL1}</a></p><p><a href="mailto:{MAIL2}">{MAIL2}</a></p></div>
<div><span class="ico">{icon('pin')}</span><h3>Dirección</h3><p>{ADDR}</p><p><a href="{MAP}" target="_blank" rel="noopener">Ver en Google Maps</a></p></div>
<div><span class="ico">{icon('clock')}</span><h3>Horario</h3><p><span class="pend">Pendiente de confirmar</span></p></div>
</div>
</div></section>

<section class="band alt"><div class="in split top">
<div>
<span class="kicker">Cotización</span>
<h2>Solicite una cotización</h2>
<p class="lead">Complete el formulario y se abrirá WhatsApp con su mensaje listo para enviar a Billytec.</p>
<p>Si prefiere, llámenos al celular {tel(TEL1)} o a la oficina al {tel(TEL2)}.</p>
<ul class="ticks"><li>Respuesta rápida</li><li>Trabajos de calidad y garantizados</li><li>A pequeña o gran escala</li></ul>
<div class="boss"><p>Gerente y propietario</p><b>Ing. Willian Noe López Castellanos</b></div>
</div>
<form id="cf">
<div class="row2"><label>Nombre<input id="nombre" name="nombre" required autocomplete="name"></label>
<label>Teléfono<input id="telefono" name="telefono" type="tel" autocomplete="tel"></label></div>
<label>Correo electrónico (opcional)<input id="correo" name="correo" type="email" autocomplete="email"></label>
<label>Servicio<select id="servicio" name="servicio">{opts}</select></label>
<label>Mensaje<textarea id="mensaje" name="mensaje" required placeholder="Describa la pieza o el trabajo, medidas y cantidad"></textarea></label>
<button class="btn" type="submit">{WA_SVG}Enviar por WhatsApp</button>
<p class="note" id="fmsg" role="status"></p>
</form>
</div></section>''')
print('ok')
