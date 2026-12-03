#!/usr/bin/env python3
"""Air Energy A/C & Heating · generador del sitio.

Edita los textos aquí y ejecuta:  python3 _src/build.py
Genera index.html, cada carpeta de página (air-conditioning/, heating/...), las landing pages de anuncios (lp/...),
thank-you/, 404.html y sitemap.xml. Estilos en assets/site.css, comportamiento en assets/site.js,
medición (GA4 / Google Ads) en assets/tracking.js.

Cada texto se escribe en inglés y español con tx(en, es). El HTML sale en inglés (idioma por defecto)
y el botón EN/ES cambia todo desde el diccionario que se incrusta en cada página.
"""
import html, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://airenergyac.dgp-link.com'   # Cambiar a https://www.airenergyac.com cuando el dominio apunte aquí
PHONE = '(713) 777-9000'
TEL = 'tel:+17137779000'
WA = '12813029085'
EMAIL = 'info@airenergyac.com'
STREET = '13955 Murphy Rd, Suite 214'
CITY = 'Stafford, TX 77477'
MAPS = 'https://www.google.com/maps/search/?api=1&query=' + 'Air+Energy+A%2FC+%26+Heating+13955+Murphy+Rd+Suite+214+Stafford+TX+77477'
REVIEWS = MAPS  # Reemplazar por el enlace directo a las reseñas de Google Business cuando el cliente lo envíe
BBB = 'https://www.bbb.org/search?find_text=Air%20Energy%20A%2FC%20%26%20Heating&find_loc=Stafford%2C%20TX'
AREAS = ['Stafford', 'Houston', 'Sugar Land', 'Missouri City', 'Richmond', 'Rosenberg', 'Katy', 'Pearland', 'Bellaire', 'Meadows Place', 'Fresno', 'Fulshear']

# ---------- texts ----------
class Dict:
    def __init__(self): self.en, self.es, self.n = {}, {}, 0
    def key(self, en, es):
        self.n += 1; k = 'k%d' % self.n
        self.en[k], self.es[k] = en, es
        return k
D = Dict()

def tx(en, es, tag='span', attrs=''):
    k = D.key(en, es)
    return f'<{tag} data-t="{k}"{(" " + attrs) if attrs else ""}>{en}</{tag}>'

def aria(en, es):
    return f'aria-label="{html.escape(en)}" data-t-aria="{D.key(en, es)}"'

def alt(en, es):
    return f'alt="{html.escape(en)}" data-t-alt="{D.key(en, es)}"'

def ph(en, es):
    return f'placeholder="{html.escape(en)}" data-t-ph="{D.key(en, es)}"'

# ---------- icons ----------
ICONS = {
 'phone': '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
 'snow': '<path d="M12 2v20M2 12h20M4.9 4.9l14.2 14.2M19.1 4.9 4.9 19.1M9 4l3 3 3-3M9 20l3-3 3 3M4 9l3 3-3 3M20 9l-3 3 3 3"/>',
 'wrench': '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9l-3.8 3.8z"/>',
 'clip': '<rect x="8" y="2" width="8" height="4" rx="1"/><path d="M16 4h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h2M9 14l2 2 4-4"/>',
 'flame': '<path d="M8.5 14.5A2.5 2.5 0 0 0 11 12c0-1.4-.5-2-1-3-1.1-2.1-.2-4 2-6 .5 2.5 2 4.9 4 6.5 2 1.6 3 3.5 3 5.5a7 7 0 1 1-14 0c0-1.2.4-2.3 1-3a2.5 2.5 0 0 0 2.5 2.5z"/>',
 'shield': '<path d="M20 13c0 5-3.5 7.5-7.7 9a1 1 0 0 1-.6 0C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.2-2.7a1.2 1.2 0 0 1 1.6 0C14.5 3.8 17 5 19 5a1 1 0 0 1 1 1zM9 12l2 2 4-4"/>',
 'award': '<circle cx="12" cy="8" r="6"/><path d="M15.5 12.9 17 22l-5-3-5 3 1.5-9.1"/>',
 'tag': '<path d="M12.6 2.6A2 2 0 0 0 11.2 2H4a2 2 0 0 0-2 2v7.2a2 2 0 0 0 .6 1.4l8.7 8.7a2.4 2.4 0 0 0 3.4 0l6.6-6.6a2.4 2.4 0 0 0 0-3.4z"/><path d="M7.5 7.5h.01"/>',
 'cal': '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18M9 16l2 2 4-4"/>',
 'mail': '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-8.9 5.7a2 2 0 0 1-2.2 0L2 7"/>',
 'pin': '<path d="M20 10c0 5-5.5 10.2-7.4 11.8a1 1 0 0 1-1.2 0C9.5 20.2 4 15 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
 'chat': '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22z"/>',
 'home': '<path d="M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-7H9v7H4a1 1 0 0 1-1-1z"/>',
 'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
 'chev': '<path d="m6 9 6 6 6-6"/>',
 'menu': '<path d="M4 6h16M4 12h16M4 18h16"/>',
 'x': '<path d="M18 6 6 18M6 6l12 12"/>',
 'check': '<path d="M20 6 9 17l-5-5"/>',
 'wind': '<path d="M17.7 7.7a2.5 2.5 0 1 1 1.8 4.3H2M9.6 4.6A2 2 0 1 1 11 8H2M12.6 19.4A2 2 0 1 0 14 16H2"/>',
 'building': '<path d="M6 22V4a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v18z"/><path d="M6 12H4a2 2 0 0 0-2 2v6a2 2 0 0 0 2 2h2M18 9h2a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-2M10 6h4M10 10h4M10 14h4M10 18h4"/>',
 'apt': '<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M9 22v-4h6v4M8 6h.01M12 6h.01M16 6h.01M8 10h.01M12 10h.01M16 10h.01M8 14h.01M12 14h.01M16 14h.01"/>',
 'split': '<rect x="2" y="4" width="20" height="9" rx="2"/><path d="M6 10h12M7 16.5c0 1 1 1 1 2s-1 1-1 2M12 16.5c0 1 1 1 1 2s-1 1-1 2M17 16.5c0 1 1 1 1 2s-1 1-1 2"/>',
 'duct': '<path d="M2 7h10a7 7 0 0 1 7 7v8M2 14h8a2 2 0 0 1 2 2v6M2 5v11M10 22h11"/>',
 'dryer': '<rect x="3" y="2" width="18" height="20" rx="2"/><circle cx="12" cy="13" r="5"/><path d="M7 6h.01M10 6h.01M14 6h4"/>',
 'card': '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20M6 15h4"/>',
 'clock': '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 'users': '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
 'refresh': '<path d="M3 12a9 9 0 0 1 15-6.7L21 8M21 3v5h-5M21 12a9 9 0 0 1-15 6.7L3 16M3 21v-5h5"/>',
 'zap': '<path d="M13 2 3 14h9l-1 8 10-12h-9z"/>',
 'drop': '<path d="M12 22a7 7 0 0 0 7-7c0-2-1-3.9-3-5.5S12.5 5 12 2.5c-.5 2.5-2 4.9-4 6.5S5 13 5 15a7 7 0 0 0 7 7z"/>',
 'thermo': '<path d="M14 4v10.5a4 4 0 1 1-4 0V4a2 2 0 0 1 4 0z"/>',
 'nav': '<path d="m3 11 19-9-9 19-2-8-8-2z"/>',
 'star': '<path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.9-6.2-3.3-6.2 3.3L7 14.1 2 9.3l6.9-1z"/>',
 'lang': '<circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 4 10 15 15 0 0 1-4 10 15 15 0 0 1-4-10 15 15 0 0 1 4-10z"/>',
}
WA_PATH = '<path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1-.2.3-.8 1-.9 1.1-.2.2-.3.2-.6.1-.3-.2-1.3-.5-2.4-1.5-.9-.8-1.5-1.8-1.7-2.1-.2-.3 0-.5.1-.6l.5-.5c.1-.2.2-.3.3-.5.1-.2 0-.4 0-.5C10 8.8 9.4 7.3 9.1 6.7c-.2-.6-.4-.5-.6-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.8-.7 2-1.4.2-.7.2-1.3.2-1.4-.1-.1-.3-.2-.7-.2zM12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.3c-1.5 0-3-.4-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.3 8.3 0 1 1 12 20.3z"/>'

def ic(name, cls='ico'):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{name}"/></svg>'

def sprite():
    out = ['<svg width="0" height="0" style="position:absolute" aria-hidden="true">']
    for k, v in ICONS.items():
        out.append(f'<symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>')
    out.append(f'<symbol id="i-wa" viewBox="0 0 24 24">{WA_PATH}</symbol></svg>')
    return '\n'.join(out)

# ---------- navigation ----------
NAV = [
 ('home', '/', 'Home', 'Inicio', []),
 ('ac', '/air-conditioning/', 'Air Conditioning', 'Aire Acondicionado', [
    ('#repair', 'snow', 'Repair, Replacement &amp; Maintenance', 'Reparación, reemplazo y mantenimiento'),
    ('#mini-split', 'split', 'Mini-Split Systems', 'Sistemas mini-split')]),
 ('heat', '/heating/', 'Heating', 'Calefacción', [
    ('#repair', 'flame', 'Repair, Replacement &amp; Maintenance', 'Reparación, reemplazo y mantenimiento')]),
 ('iaq', '/indoor-air-quality/', 'Indoor Air Quality', 'Calidad del Aire', [
    ('#ducts', 'duct', 'Air Duct Cleaning &amp; Replacement', 'Limpieza y reemplazo de ductos'),
    ('#purification', 'wind', 'Air Purification', 'Purificación del aire'),
    ('#dryer-vent', 'dryer', 'Dryer Vent Cleaning', 'Limpieza de ductos de secadora')]),
 ('com', '/commercial/', 'Commercial HVAC', 'HVAC Comercial', [
    ('#services', 'building', 'Commercial Services', 'Servicios comerciales'),
    ('#property-management', 'apt', 'Apartments &amp; Property Management', 'Apartamentos y administración de propiedades')]),
 ('fin', '/financing/', 'Financing', 'Financiamiento', []),
 ('about', '/about/', 'About Us', 'Sobre Nosotros', []),
]

def lang_switch():
    return ('<div class="lang" role="group" aria-label="Language / Idioma">'
            '<button type="button" data-lang="en" aria-pressed="true" aria-label="English">EN</button>'
            '<button type="button" data-lang="es" aria-pressed="false" aria-label="Español">ES</button></div>')

def call_btn(cls='btn btn-y call'):
    return (f'<a class="{cls}" href="{TEL}" {aria("Call " + PHONE, "Llamar al " + PHONE)}>{ic("phone")}'
            f'{tx("Call", "Llamar", attrs='class="lbl"')}<span class="num">{PHONE}</span></a>')

def header(cur, landing=False):
    if landing:
        return (f'<header class="hdr lp-hdr" id="hdr"><div class="wrap hdr-in">'
                f'<a class="brand" href="/" aria-label="Air Energy A/C &amp; Heating"><img src="/assets/logo.svg" alt="Air Energy · Air Conditioning &amp; Heating" width="661" height="196"></a>'
                f'{lang_switch()}{call_btn()}</div></header>')
    util = (f'<div class="util"><div class="wrap">'
            f'<span>{ic("pin")}{STREET}, {CITY}</span><span>{ic("shield")}{tx("Texas License", "Licencia de Texas")} TACLB84520</span>'
            f'<span>{ic("award")}{tx("BBB A+ Accredited", "Acreditados BBB A+")}</span>{lang_switch()}</div></div>')
    items = []
    for key, href, en, es, subs in NAV:
        if key == 'home':
            continue
        cur_attr = ' aria-current="page"' if key == cur else ''
        if subs:
            drop = ''.join(f'<li><a href="{href}{h}">{ic(i)}{tx(se, ss)}</a></li>' for h, i, se, ss in subs)
            items.append(f'<li><a href="{href}"{cur_attr}>{tx(en, es)}{ic("chev")}</a><ul class="drop">{drop}</ul></li>')
        else:
            items.append(f'<li><a href="{href}"{cur_attr}>{tx(en, es)}</a></li>')
    nav = f'<ul class="nav">{"".join(items)}</ul>'
    return (f'<header class="hdr" id="hdr">{util}<div class="wrap hdr-in">'
            f'<a class="brand" href="/" aria-label="Air Energy A/C &amp; Heating"><img src="/assets/logo.svg" alt="Air Energy · Air Conditioning &amp; Heating" width="661" height="196"></a>'
            f'<nav {aria("Main menu", "Menú principal")}>{nav}</nav>{lang_switch().replace('class="lang"', 'class="lang lang-m"', 1)}{call_btn()}'
            f'<button class="burger" id="burger" type="button" aria-controls="mnav" aria-expanded="false" {aria("Open menu", "Abrir menú")}>{ic("menu")}</button>'
            f'</div></header>' + mobile_menu(cur))

def mobile_menu(cur):
    rows = []
    for n, (key, href, en, es, subs) in enumerate(NAV):
        cur_attr = ' aria-current="page"' if key == cur else ''
        tog = sub = ''
        if subs:
            tog = f'<button class="tog" type="button" aria-expanded="false" aria-controls="ms{n}" {aria("Show options", "Ver opciones")}>{ic("chev")}</button>'
            sub = f'<ul class="sub" id="ms{n}">' + ''.join(f'<li><a href="{href}{h}">{tx(se, ss)}</a></li>' for h, i, se, ss in subs) + '</ul>'
        rows.append(f'<li><div class="row"><a href="{href}"{cur_attr}>{tx(en, es)}</a>{tog}</div>{sub}</li>')
    return (f'<div class="mnav" id="mnav" aria-hidden="true" inert role="dialog" aria-modal="true" {aria("Menu", "Menú")}><div class="wrap">'
            f'<div class="mnav-top"><img src="/assets/logo.svg" alt="" width="661" height="196">'
            f'<button class="burger" id="mclose" type="button" {aria("Close menu", "Cerrar menú")}>{ic("x")}</button></div>'
            f'<ul>{"".join(rows)}</ul>'
            f'<div class="mnav-cta"><a class="btn btn-y" href="{TEL}">{ic("phone")}{tx("Call", "Llamar")} {PHONE}</a>'
            f'<a class="btn btn-ghost" href="#schedule" data-pre="service|">{tx("Schedule service", "Programar servicio")}{ic("arrow", "ico ico-go")}</a>'
            f'{lang_switch()}<p class="mnav-meta">{STREET}, {CITY}<br>{tx("Texas License", "Licencia de Texas")} TACLB84520 · BBB A+</p></div>'
            f'</div></div>')

# ---------- shared blocks ----------
def creds_list(cls='creds'):
    return (f'<ul class="{cls}">'
            f'<li><span class="cico">{ic("shield")}</span><span>{tx("Texas License", "Licencia de Texas")}<small>TACLB84520</small></span></li>'
            f'<li><span class="cico">{ic("award")}</span><span>{tx("BBB A+ Accredited", "Acreditados BBB A+")}<small>{tx("Since 1993", "Desde 1993")}</small></span></li>'
            f'<li><span class="cico">{ic("cal")}</span><span>{tx("30+ years", "Más de 30 años")}<small>{tx("in business", "en el mercado")}</small></span></li></ul>')

def tags(items):
    return '<ul class="tags">' + ''.join(f'<li>{ic(i)}{tx(en, es)}</li>' for i, en, es in items) + '</ul>'

def cta_pair(pre='service|', sched_en='Schedule service', sched_es='Programar servicio'):
    return (f'<div class="cta"><a class="btn btn-y" href="#schedule" data-pre="{pre}">{tx(sched_en, sched_es)}{ic("arrow", "ico ico-go")}</a>'
            f'<a class="btn btn-ghost" href="{TEL}">{ic("phone")}{tx("Call", "Llamar")}&nbsp;{PHONE}</a></div>')

def checks(items):
    return '<ul class="checks">' + ''.join(f'<li>{ic("check")}{tx(en, es)}</li>' for en, es in items) + '</ul>'

def feats(items, cls='feats three'):
    return f'<div class="{cls}">' + ''.join(
        f'<div class="feat" data-r style="--i:{n}"><span class="cico">{ic(i)}</span><div>{tx(h, hs, "h3")}{tx(p, ps, "p")}</div></div>'
        for n, (i, h, hs, p, ps) in enumerate(items)) + '</div>'

def band(h_en, h_es, p_en, p_es, pre='service|'):
    return (f'<section class="band"><div class="wrap band-in"><div data-r>{tx(h_en, h_es, "h2")}{tx(p_en, p_es, "p")}</div>'
            f'<div data-r style="--i:1">{cta_pair(pre)}</div></div></section>')

def panel(icon, cap_en, cap_es):
    return f'<div class="panel" data-r style="--i:1"><span class="big">{ic(icon)}</span>{tx(cap_en, cap_es, "span", "class=\"cap\"")}</div>'

def media(src, w, h, a_en, a_es):
    return f'<div class="media" data-r style="--i:1"><img src="{src}" width="{w}" height="{h}" {alt(a_en, a_es)} loading="lazy"></div>'

def trust_section(about=True):
    return (f'<section class="sec dark" id="reviews"><div class="wrap">'
            f'<div class="sec-head" data-r>{tx("Trusted for 30+ years", "Confianza por más de 30 años", "span", "class=\"eyebrow\"")}'
            f'{tx("Reviews and credentials you can check", "Reseñas y credenciales que puede verificar", "h2")}'
            f'{tx("Do not take our word for it. Read what our customers say and look us up.", "No tiene que creernos a ciegas. Lea lo que dicen nuestros clientes y búsquenos.", "p")}</div>'
            f'<div class="trust">'
            f'<div class="tcard" data-r><span class="tbig">Google</span>{tx("Customer reviews", "Reseñas de clientes", "h3")}'
            f'{tx("See what homeowners and businesses say about our work on Google.", "Vea lo que dicen hogares y negocios sobre nuestro trabajo en Google.", "p")}'
            f'<a class="btn btn-y" href="{REVIEWS}" target="_blank" rel="noopener">{tx("Read our reviews", "Leer reseñas")}{ic("arrow", "ico ico-go")}</a></div>'
            f'<div class="tcard" data-r style="--i:1"><span class="tbig">A+</span>{tx("BBB Accredited Business", "Empresa acreditada por el BBB", "h3")}'
            f'{tx("A+ rating with the Better Business Bureau, accredited since 1993.", "Calificación A+ en el Better Business Bureau, acreditados desde 1993.", "p")}'
            f'<a class="btn btn-ghost" href="{BBB}" target="_blank" rel="noopener">{tx("View on BBB", "Ver en el BBB")}{ic("arrow", "ico ico-go")}</a></div>'
            f'<div class="tcard" data-r style="--i:2"><span class="tbig">30+</span>{tx("Years in business", "Años en el mercado", "h3")}'
            f'{tx("Texas licensed air conditioning contractor, license TACLB84520.", "Contratista de aire acondicionado con licencia de Texas TACLB84520.", "p")}'
            + (f'<a class="btn btn-ghost" href="/about/">{tx("About us", "Sobre nosotros")}{ic("arrow", "ico ico-go")}</a>' if about else f'<a class="btn btn-ghost" href="{TEL}">{ic("phone")}{PHONE}</a>') + '</div>'
            f'</div></div></section>')

def areas_section():
    chips = ''.join(f'<li>{ic("pin")}{a}</li>' for a in AREAS)
    return (f'<section class="sec" id="areas"><div class="wrap areas">'
            f'<div data-r>{tx("Service areas", "Áreas de servicio", "span", "class=\"eyebrow\"")}'
            f'{tx("Serving Stafford, Houston and nearby cities", "Atendemos Stafford, Houston y ciudades cercanas", "h2", "style=\"margin:12px 0 28px\"")}'
            f'<ul class="chips">{chips}<li>{ic("pin")}{tx("And surrounding areas", "Y áreas cercanas")}</li></ul></div>'
            f'<div class="office" data-r style="--i:1">{tx("Our office", "Nuestra oficina", "h3")}'
            f'<address>Air Energy A/C &amp; Heating<br>{STREET}<br>{CITY}</address>'
            f'<a class="btn btn-y" href="{MAPS}" target="_blank" rel="noopener">{ic("nav")}{tx("Get directions", "Cómo llegar")}</a></div>'
            f'</div></section>')

SERVICES = [
 ('AC repair', 'Reparación de aire acondicionado'),
 ('AC replacement / new system', 'Reemplazo / equipo nuevo de A/C'),
 ('AC maintenance', 'Mantenimiento de A/C'),
 ('Mini-split system', 'Sistema mini-split'),
 ('Heating repair', 'Reparación de calefacción'),
 ('Heating replacement', 'Reemplazo de calefacción'),
 ('Heating maintenance', 'Mantenimiento de calefacción'),
 ('Air duct cleaning or replacement', 'Limpieza o reemplazo de ductos'),
 ('Air purification', 'Purificación del aire'),
 ('Dryer vent cleaning', 'Limpieza de ducto de secadora'),
 ('Maintenance plan', 'Plan de mantenimiento'),
 ('Commercial HVAC', 'HVAC comercial'),
 ('Other', 'Otro'),
]

def form_block(service='AC repair', request='service', title=None):
    opts = ''.join(f'<option value="{v}"{" selected" if v == service else ""} data-t="{D.key(v, s)}">{v}</option>' for v, s in SERVICES)
    s_chk = ' checked' if request == 'service' else ''
    e_chk = ' checked' if request == 'estimate' else ''
    h_en, h_es = title or ('Schedule service or get a free estimate', 'Programe servicio o pida un presupuesto gratis')
    return (f'<form class="form" id="form" action="https://formsubmit.co/airenergyac@gmail.com" method="POST" novalidate data-r>'
            f'{tx(h_en, h_es, "h2")}{tx("Send your details and we will call you to confirm the day and time.", "Envíe sus datos y le llamamos para confirmar el día y la hora.", "p")}'
            f'<input type="hidden" name="_subject" value="New website request · Air Energy A/C &amp; Heating">'
            f'<input type="hidden" name="_template" value="table"><input type="hidden" name="_captcha" value="false">'
            f'<div class="hp" aria-hidden="true"><label>Leave empty<input type="text" name="_honey" tabindex="-1" autocomplete="off"></label></div>'
            f'<fieldset class="seg" style="border:0;margin-inline:0"><legend class="sr" style="position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)">{tx("What do you need?", "¿Qué necesita?")}</legend>'
            f'<label><input type="radio" name="Request" value="Schedule service"{s_chk}><span>{tx("Schedule service", "Programar servicio")}</span></label>'
            f'<label><input type="radio" name="Request" value="Free replacement estimate"{e_chk}><span>{tx("Free replacement estimate", "Presupuesto de reemplazo gratis")}</span></label></fieldset>'
            f'<div class="fields">'
            f'<div class="field"><label for="f-name">{tx("Name", "Nombre")}</label><input id="f-name" name="Name" autocomplete="name" required aria-describedby="e-name">{tx("Enter your name.", "Escriba su nombre.", "span", "class=\"err\" id=\"e-name\"")}</div>'
            f'<div class="field"><label for="f-tel">{tx("Phone", "Teléfono")}</label><input id="f-tel" name="Phone" type="tel" inputmode="tel" autocomplete="tel" required placeholder="(713) 555-0100" aria-describedby="e-tel">{tx("Enter a 10-digit phone number so we can call you.", "Escriba un teléfono de 10 dígitos para poder llamarle.", "span", "class=\"err\" id=\"e-tel\"")}</div>'
            f'<div class="field"><label for="f-mail">{tx("Email", "Correo")} {tx("(optional)", "(opcional)", "span", "class=\"opt\"")}</label><input id="f-mail" name="email" type="email" autocomplete="email" aria-describedby="e-mail">{tx("Check the email: it looks incomplete.", "Revise el correo: parece incompleto.", "span", "class=\"err\" id=\"e-mail\"")}</div>'
            f'<div class="field"><label for="f-zip">{tx("ZIP code", "Código postal")} {tx("(optional)", "(opcional)", "span", "class=\"opt\"")}</label><input id="f-zip" name="ZIP" inputmode="numeric" autocomplete="postal-code" maxlength="10"></div>'
            f'<div class="field"><label for="f-svc">{tx("Service", "Servicio")}</label><select id="f-svc" name="Service">{opts}</select></div>'
            f'<div class="field"><label for="f-date">{tx("Preferred date", "Fecha preferida")} {tx("(optional)", "(opcional)", "span", "class=\"opt\"")}</label><input id="f-date" name="Preferred date" type="date"></div>'
            f'<div class="field full"><label for="f-msg">{tx("Message", "Mensaje")} {tx("(optional)", "(opcional)", "span", "class=\"opt\"")}</label><textarea id="f-msg" name="Message" {ph("Tell us what is going on with your system", "Cuéntenos qué pasa con su equipo")}></textarea></div>'
            f'</div>'
            f'<button class="btn btn-blue" type="submit" id="send">{tx("Send request", "Enviar solicitud")}{ic("arrow", "ico ico-go")}</button>'
            f'<p class="status" id="status" role="status" aria-live="polite"></p>'
            f'{tx("We only use your details to contact you about your request.", "Solo usamos sus datos para contactarle sobre su solicitud.", "p", "class=\"note\"")}</form>')

def schedule_section(service='AC repair', request='service'):
    return (f'<section class="sec mist on-light" id="schedule"><div class="wrap contact-in">'
            f'<div class="reach" data-r>{tx("Contact us", "Contáctenos", "span", "class=\"eyebrow\"")}'
            f'{tx("Let’s get your system running", "Pongamos su equipo a funcionar", "h2", "style=\"margin-top:12px\"")}'
            f'{tx("If it is urgent, calling is fastest. You can also book online and we will confirm by phone.", "Si es urgente, lo más rápido es llamar. También puede agendar en línea y le confirmamos por teléfono.", "p")}'
            f'<ul class="reach-list">'
            f'<li><a href="{TEL}"><span class="rico">{ic("phone")}</span><span>{tx("Phone", "Teléfono", "small")}<strong>{PHONE}</strong></span></a></li>'
            f'<li><a href="mailto:{EMAIL}"><span class="rico">{ic("mail")}</span><span>{tx("Email", "Correo", "small")}<strong>{EMAIL}</strong></span></a></li>'
            f'<li><a href="https://wa.me/{WA}" data-wa target="_blank" rel="noopener"><span class="rico">{ic("wa")}</span><span><small>WhatsApp</small><strong>{tx("Message us", "Escríbanos")}</strong></span></a></li>'
            f'<li><a href="{MAPS}" target="_blank" rel="noopener"><span class="rico">{ic("pin")}</span><span>{tx("Office", "Oficina", "small")}<strong>{STREET}, {CITY}</strong></span></a></li>'
            f'</ul>'
            f'<img class="mascot" src="/assets/mascota-420.webp" width="420" height="521" {alt("Energ-E, the Air Energy mascot: a smiling AC unit with a cap and blue sneakers giving a thumbs up", "Energ-E, la mascota de Air Energy: un equipo de aire acondicionado sonriente con gorra y tenis azules, levantando el pulgar")} loading="lazy"></div>'
            f'{form_block(service, request)}</div></section>')

def footer(landing=False):
    cols = ''
    if not landing:
        svc = [('/air-conditioning/', 'Air Conditioning', 'Aire acondicionado'), ('/air-conditioning/#mini-split', 'Mini-Split Systems', 'Sistemas mini-split'),
               ('/heating/', 'Heating', 'Calefacción'), ('/indoor-air-quality/', 'Indoor Air Quality', 'Calidad del aire'), ('/commercial/', 'Commercial HVAC', 'HVAC comercial')]
        co = [('/about/', 'About Us', 'Sobre nosotros'), ('/financing/', 'Financing', 'Financiamiento'), ('/#offers', 'Special Offers', 'Ofertas especiales'),
              ('/#areas', 'Service Areas', 'Áreas de servicio'), ('/#reviews', 'Reviews', 'Reseñas')]
        cols = (f'<div>{tx("Services", "Servicios", "h3")}<ul>' + ''.join(f'<li><a href="{h}">{tx(e, s)}</a></li>' for h, e, s in svc) + '</ul></div>'
                f'<div>{tx("Company", "Empresa", "h3")}<ul>' + ''.join(f'<li><a href="{h}">{tx(e, s)}</a></li>' for h, e, s in co) + '</ul></div>')
    return (f'<footer class="ftr"><div class="wrap"><div class="ftr-in">'
            f'<div><img class="logo" src="/assets/logo-full.svg" alt="Air Energy · Air Conditioning &amp; Heating · Your Trusted Company" width="661" height="264" loading="lazy">'
            f'<p class="ftr-meta">{tx("Texas License", "Licencia de Texas")} TACLB84520<br>{tx("BBB Accredited Business, A+ rating", "Empresa acreditada por el BBB, calificación A+")}</p></div>'
            f'{cols}<div>{tx("Contact", "Contacto", "h3")}<ul>'
            f'<li><a href="{TEL}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li>'
            f'<li><a href="https://wa.me/{WA}" data-wa target="_blank" rel="noopener">WhatsApp</a></li>'
            f'<li><address><a href="{MAPS}" target="_blank" rel="noopener">{STREET}<br>{CITY}</a></address></li></ul></div></div>'
            f'<div class="legal"><span>© <span id="yr">2026</span> Air Energy A/C &amp; Heating. {tx("All rights reserved.", "Todos los derechos reservados.")}</span>'
            f'<span>{tx("Designed by", "Diseñado por")} <a href="https://dgpglobalgroup.com" target="_blank" rel="noopener">DGP Global Group</a></span></div>'
            f'<p class="credits">{tx("Reference photos:", "Fotos de referencia:")} U.S. Air Force {tx("(public domain)", "(dominio público)")} · rawpixel (CC0) · Jason Villanueva (CC0) · Shixart1985 (<a href="https://creativecommons.org/licenses/by/2.0/" target="_blank" rel="noopener license">CC BY 2.0</a>) · P199 {tx("(public domain)", "(dominio público)")} · <a href="https://unsplash.com" target="_blank" rel="noopener">Unsplash</a></p>'
            f'</div></footer>'
            f'<div class="abar"><a class="btn btn-y" href="{TEL}">{ic("phone")}{tx("Call now", "Llamar")}</a>'
            f'<a class="btn btn-blue" href="#schedule" data-pre="service|">{ic("cal")}{tx("Schedule", "Agendar")}</a>'
            f'<a class="btn wab" href="https://wa.me/{WA}" data-wa target="_blank" rel="noopener" aria-label="WhatsApp"><svg aria-hidden="true"><use href="#i-wa"/></svg></a></div>'
            f'<a class="wa" href="https://wa.me/{WA}" data-wa target="_blank" rel="noopener" {aria("Message us on WhatsApp", "Escríbanos por WhatsApp")}><svg aria-hidden="true"><use href="#i-wa"/></svg><span>WhatsApp</span></a>')

def ld_business():
    return {
        '@context': 'https://schema.org', '@type': 'HVACBusiness', '@id': SITE + '/#business',
        'name': 'Air Energy A/C & Heating', 'alternateName': 'Air Energy AC', 'slogan': 'Your Trusted Company',
        'url': SITE + '/', 'logo': SITE + '/assets/logo-full-on-light.svg', 'image': SITE + '/assets/og.jpg',
        'telephone': '+1-713-777-9000', 'email': EMAIL,
        'address': {'@type': 'PostalAddress', 'streetAddress': STREET, 'addressLocality': 'Stafford', 'addressRegion': 'TX', 'postalCode': '77477', 'addressCountry': 'US'},
        'areaServed': [{'@type': 'City', 'name': a + ', TX'} for a in AREAS],
        'knowsLanguage': ['en', 'es'],
        'hasCredential': {'@type': 'EducationalOccupationalCredential', 'credentialCategory': 'license', 'identifier': 'TACLB84520'},
    }

def page(path, cur, title, desc, body, crumbs=None, noindex=False, landing=False, thanks=False):
    """title/desc are (en, es) tuples."""
    global D
    dic_en, dic_es = D.en, D.es
    dic_en.update({'title': title[0], 'desc': desc[0], 'waMsg': 'Hi, I would like information about your air conditioning and heating services.',
                   'sending': 'Sending…', 'send': 'Send request', 'fail': f'It could not be sent. Call us at {PHONE} or try again.'})
    dic_es.update({'title': title[1], 'desc': desc[1], 'waMsg': 'Hola, quiero información sobre sus servicios de aire acondicionado y calefacción.',
                   'sending': 'Enviando…', 'send': 'Enviar solicitud', 'fail': f'No se pudo enviar. Llámenos al {PHONE} o intente de nuevo.'})
    url = SITE + path
    ld = [ld_business()]
    if crumbs:
        ld.append({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + h} for i, (n, h) in enumerate(crumbs)]})
    robots = '<meta name="robots" content="noindex, follow">\n' if noindex else ''
    hdr_html, ftr_html, skip_html = header(cur, landing), footer(landing), tx("Skip to content", "Ir al contenido")
    t_json = json.dumps({'en': dic_en, 'es': dic_es}, ensure_ascii=False).replace('</', '<\\/')
    hero_pre = '<link rel="preload" as="image" href="/assets/hero.webp" imagesrcset="/assets/hero-900.webp 900w, /assets/hero.webp 1920w" imagesizes="100vw">\n' if path == '/' else ''
    doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title[0])}</title>
<meta name="description" content="{html.escape(desc[0])}">
{robots}<meta name="theme-color" content="#071233">
<link rel="canonical" href="{url}">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/favicon-48.png" sizes="48x48" type="image/png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Air Energy A/C &amp; Heating">
<meta property="og:title" content="{html.escape(title[0])}">
<meta property="og:description" content="{html.escape(desc[0])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Air Energy A/C &amp; Heating · Stafford &amp; Houston, TX · {PHONE}">
<meta property="og:locale" content="en_US">
<meta property="og:locale:alternate" content="es_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title[0])}">
<meta name="twitter:description" content="{html.escape(desc[0])}">
<meta name="twitter:image" content="{SITE}/assets/og.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,700;0,800;1,800;1,900&amp;family=Source+Sans+3:wght@400;600&amp;display=swap" rel="stylesheet">
{hero_pre}<link rel="stylesheet" href="/assets/site.css?v={VERSION}">
<script>document.documentElement.className='js'</script>
<script src="/assets/tracking.js?v={VERSION}"></script>
<script type="application/ld+json">{json.dumps(ld if len(ld) > 1 else ld[0], ensure_ascii=False)}</script>
</head>
<body{' data-thanks' if thanks else ''}>
{skip_html.replace("<span ", "<a class=\"skip\" href=\"#main\" ", 1).replace("</span>", "</a>")}
{sprite()}
{hdr_html}
<main id="main">
{body}
</main>
{ftr_html}
<script>window.T={t_json}</script>
<script src="/assets/site.js?v={VERSION}" defer></script>
</body>
</html>
'''
    if 'id="schedule"' not in body:
        doc = doc.replace('href="#schedule"', 'href="/#schedule"')
    out = os.path.join(ROOT, path.lstrip('/'), 'index.html') if path.endswith('/') else os.path.join(ROOT, path.lstrip('/'))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w', encoding='utf-8') as f:
        f.write(doc)
    D = Dict()
    return path

def phero(crumb_en, crumb_es, h1_en, h1_es, lead_en, lead_es, tag_items, img=None, pre='service|', sched=('Schedule service', 'Programar servicio')):
    bg = f'<img class="phero-bg" src="{img[0]}" width="{img[1]}" height="{img[2]}" alt="" fetchpriority="high">' if img else ''
    crumbs = (f'<ol class="crumbs"><li><a href="/">{tx("Home", "Inicio")}</a></li><li aria-current="page">{tx(crumb_en, crumb_es)}</li></ol>')
    return (f'<section class="phero">{bg}<div class="wrap">{crumbs}{tx(h1_en, h1_es, "h1")}{tx(lead_en, lead_es, "p", "class=\"lead\"")}'
            f'{cta_pair(pre, *sched)}{tags(tag_items)}</div></section>')

STD_TAGS = [('tag', 'Free replacement estimates', 'Presupuestos de reemplazo gratis'), ('card', 'Financing available', 'Financiamiento disponible'), ('shield', 'Licensed TACLB84520', 'Licencia TACLB84520')]

# ---------- pages ----------
def home():
    body = (
     f'<section class="hero"><div class="hero-media"><img class="hero-bg" src="/assets/hero.webp" srcset="/assets/hero-900.webp 900w, /assets/hero.webp 1920w" sizes="100vw" width="1920" height="1280" {alt("Technician checking an air conditioning system’s pressure with manifold gauges", "Técnico midiendo la presión de un equipo de aire acondicionado con manómetros")} fetchpriority="high"></div>'
     f'<div class="wrap hero-in"><div class="hero-copy">'
     f'<a class="pill" href="#schedule" data-pre="Free replacement estimate|AC replacement / new system" style="text-decoration:none">{ic("tag")}{tx("Free replacement estimates", "Presupuestos de reemplazo gratis")}</a>'
     f'{tx("Air conditioning &amp; heating <em>you can trust</em>", "Aire acondicionado y calefacción <em>de confianza</em>", "h1")}'
     f'{tx("Repair, replacement and maintenance for homes and businesses in Stafford, Houston and surrounding areas.", "Reparación, reemplazo y mantenimiento para hogares y negocios en Stafford, Houston y áreas cercanas.", "p", "class=\"hero-lead\"")}'
     f'{cta_pair()}</div></div><div class="wrap">{creds_list()}</div></section>'

     f'<section class="sec home-gap" id="services"><div class="wrap">'
     f'<div class="sec-head" data-r>{tx("Our services", "Nuestros servicios", "span", "class=\"eyebrow\"")}'
     f'{tx("Comfort for your home or business, all year", "Confort para su hogar o negocio todo el año", "h2")}</div>'
     f'<div class="cards four">'
     + svc_card('/air-conditioning/', '/assets/foto-instalacion.webp', 1024, 683, 'snow', 'Air Conditioning', 'Aire acondicionado', 'Repair, replacement, maintenance and mini-split systems.', 'Reparación, reemplazo, mantenimiento y sistemas mini-split.', 'Outdoor air conditioning units next to a brick house', 'Unidades exteriores de aire acondicionado junto a una casa de ladrillo', 0)
     + svc_card('/heating/', '/assets/foto-calefaccion.webp', 1400, 931, 'flame', 'Heating', 'Calefacción', 'Repair, replacement and maintenance for the cold days.', 'Reparación, reemplazo y mantenimiento para los días fríos.', 'Hand adjusting a digital thermostat', 'Mano ajustando un termostato digital', 1)
     + svc_card('/indoor-air-quality/', '/assets/foto-mantenimiento.webp', 1300, 993, 'wind', 'Indoor Air Quality', 'Calidad del aire', 'Air duct cleaning, air purification and dryer vent cleaning.', 'Limpieza de ductos, purificación del aire y limpieza de ductos de secadora.', 'Technician servicing an air conditioning unit', 'Técnico dando servicio a un equipo de aire acondicionado', 2)
     + svc_card('/commercial/', '/assets/foto-comercial.webp', 1400, 927, 'building', 'Commercial HVAC', 'HVAC comercial', 'Businesses, apartments and property management.', 'Negocios, apartamentos y administración de propiedades.', 'Rooftop packaged HVAC unit on a commercial building', 'Unidad de HVAC comercial en el techo de un edificio', 3)
     + '</div></div></section>'

     f'<section class="sec mist on-light" id="offers"><div class="wrap">'
     f'<div class="sec-head" data-r>{tx("Special offers", "Ofertas especiales", "span", "class=\"eyebrow\"")}'
     f'{tx("Ways to save on your comfort", "Formas de ahorrar en su confort", "h2")}</div>'
     f'<div class="offers">'
     f'<div class="offer hot" data-r>{tx("Free", "Gratis", "span", "class=\"badge\"")}<span class="cico">{ic("tag")}</span>'
     f'{tx("Free replacement estimates", "Presupuestos de reemplazo gratis", "h3")}'
     f'{tx("Thinking about a new AC or heating system? We visit, check your home and give you a replacement estimate at no cost.", "¿Piensa en un equipo nuevo de aire o calefacción? Vamos, revisamos su casa y le damos un presupuesto de reemplazo sin costo.", "p")}'
     f'<a class="btn btn-y" href="#schedule" data-pre="Free replacement estimate|AC replacement / new system">{tx("Get my free estimate", "Quiero mi presupuesto")}{ic("arrow", "ico ico-go")}</a></div>'
     f'<div class="offer" data-r style="--i:1"><span class="cico">{ic("clip")}</span>{tx("Maintenance plans", "Planes de mantenimiento", "h3")}'
     f'{tx("Regular tune-ups keep your system efficient and help prevent breakdowns. Ask us about our maintenance plans.", "El mantenimiento regular mantiene su equipo eficiente y ayuda a evitar fallas. Pregúntenos por nuestros planes.", "p")}'
     f'<a class="btn btn-line" href="#schedule" data-pre="Schedule service|Maintenance plan">{tx("Ask about plans", "Preguntar por planes")}{ic("arrow", "ico ico-go")}</a></div>'
     f'<div class="offer" data-r style="--i:2"><span class="cico">{ic("card")}</span>{tx("Financing", "Financiamiento", "h3")}'
     f'{tx("Replace your system now and pay over time, with financing options for qualified customers.", "Cambie su equipo ahora y pague a plazos, con opciones de financiamiento para clientes que califiquen.", "p")}'
     f'<a class="btn btn-line" href="/financing/">{tx("See financing", "Ver financiamiento")}{ic("arrow", "ico ico-go")}</a></div>'
     f'</div></div></section>'
     + trust_section() + areas_section() + schedule_section())
    return page('/', 'home',
        ('Air Energy A/C & Heating · AC & Heating Repair in Stafford & Houston, TX', 'Air Energy A/C & Heating · Aire acondicionado y calefacción en Stafford y Houston, TX'),
        ('AC and heating repair, replacement and maintenance in Stafford, Houston and nearby cities. Free replacement estimates. BBB A+, Texas License TACLB84520. Call (713) 777-9000.',
         'Reparación, reemplazo y mantenimiento de aire acondicionado y calefacción en Stafford, Houston y alrededores. Presupuestos de reemplazo gratis. BBB A+. Llame al (713) 777-9000.'),
        body)

def svc_card(href, src, w, h, icon, en, es, p_en, p_es, a_en, a_es, i):
    return (f'<a class="card" href="{href}" data-r style="--i:{i}"><img src="{src}" width="{w}" height="{h}" {alt(a_en, a_es)} loading="lazy">'
            f'<span class="card-ico">{ic(icon)}</span><span class="card-b">{tx(en, es, "h3")}{tx(p_en, p_es, "p")}'
            f'<span class="more">{tx("Learn more", "Ver más")}{ic("arrow")}</span></span></a>')

def ac():
    body = (phero('Air Conditioning', 'Aire acondicionado',
                  'Air conditioning repair, replacement <em>&amp; maintenance</em>', 'Reparación, reemplazo <em>y mantenimiento</em> de aire acondicionado',
                  'We keep homes and businesses in Stafford and Houston cool, from quick repairs to new systems and ductless mini-splits.',
                  'Mantenemos frescos hogares y negocios en Stafford y Houston, desde reparaciones hasta equipos nuevos y mini-splits.',
                  STD_TAGS, ('/assets/foto-instalacion.webp', 1024, 683), 'Schedule service|AC repair')
     + f'<section class="sec" id="repair"><div class="wrap">'
       f'<div class="split"><div class="txt" data-r>{tx("Repair, replacement &amp; maintenance", "Reparación, reemplazo y mantenimiento", "span", "class=\"eyebrow\"")}'
       f'{tx("Is your AC not keeping up?", "¿Su aire no da abasto?", "h2")}'
       f'{tx("Call us if your air conditioner:", "Llámenos si su aire acondicionado:", "p")}'
       + checks([('Is not cooling or blows warm air', 'No enfría o tira aire caliente'), ('Leaks water or ices up', 'Gotea agua o se congela'),
                 ('Makes loud or unusual noises', 'Hace ruidos fuertes o extraños'), ('Runs nonstop or turns on and off', 'No se apaga o prende y apaga seguido'),
                 ('Is raising your electric bill', 'Está subiendo su recibo de luz')])
       + f'{cta_pair("Schedule service|AC repair")}</div>'
       + media('/assets/foto-reparacion.webp', 1300, 867, 'Technician’s hands preparing a wire with pliers', 'Manos de un técnico preparando un cable con pinzas') + '</div>'
       f'<div style="margin-top:clamp(48px,7vw,72px)">'
       + feats([('wrench', 'AC repair', 'Reparación de A/C', 'We find the problem and fix it right, with clear answers before we start.', 'Encontramos la falla y la reparamos bien, con respuestas claras antes de empezar.'),
                ('refresh', 'AC replacement', 'Reemplazo de A/C', 'When repairs stop making sense, we help you choose the right new system. Free estimates.', 'Cuando reparar ya no conviene, le ayudamos a elegir el equipo nuevo correcto. Presupuesto gratis.'),
                ('clip', 'AC maintenance', 'Mantenimiento de A/C', 'Tune-ups that help your system run efficiently through the Texas heat.', 'Mantenimiento que ayuda a su equipo a rendir bien en el calor de Texas.')])
       + '</div></div></section>'
     + f'<section class="sec mist on-light" id="mini-split"><div class="wrap"><div class="split flip"><div class="txt" data-r>'
       f'{tx("Ductless systems", "Sistemas sin ductos", "span", "class=\"eyebrow\"")}{tx("Mini-split systems", "Sistemas mini-split", "h2")}'
       f'{tx("Efficient cooling and heating for rooms without ductwork: additions, garages, offices and more.", "Enfriamiento y calefacción eficientes para espacios sin ductos: ampliaciones, garajes, oficinas y más.", "p")}'
       + checks([('Installation of new mini-split systems', 'Instalación de sistemas mini-split nuevos'), ('Repair and maintenance', 'Reparación y mantenimiento'),
                 ('Comfort room by room', 'Confort cuarto por cuarto')])
       + f'<div class="cta"><a class="btn btn-blue" href="#schedule" data-pre="Free replacement estimate|Mini-split system">{tx("Get a free estimate", "Pedir presupuesto gratis")}{ic("arrow", "ico ico-go")}</a></div></div>'
       + media('/assets/foto-minisplit.webp', 1200, 800, 'Wall-mounted ductless mini-split air conditioner', 'Aire acondicionado mini-split montado en la pared') + '</div></div></section>'
     + band('AC not cooling? <em>Call us now</em>', '¿Su aire no enfría? <em>Llámenos ya</em>', 'Talk to a person and get your appointment scheduled.', 'Hable con una persona y agende su cita.', 'Schedule service|AC repair')
     + schedule_section('AC repair'))
    return page('/air-conditioning/', 'ac',
        ('AC Repair, Replacement & Mini-Splits in Stafford & Houston | Air Energy', 'Reparación y reemplazo de aire acondicionado en Stafford y Houston | Air Energy'),
        ('Air conditioning repair, replacement, maintenance and ductless mini-split systems in Stafford, Houston and nearby cities. Free replacement estimates. Call (713) 777-9000.',
         'Reparación, reemplazo y mantenimiento de aire acondicionado y sistemas mini-split en Stafford, Houston y alrededores. Presupuestos de reemplazo gratis.'),
        body, crumbs=[('Home', '/'), ('Air Conditioning', '/air-conditioning/')])

def heating():
    body = (phero('Heating', 'Calefacción',
                  'Heating repair, replacement <em>&amp; maintenance</em>', 'Reparación, reemplazo <em>y mantenimiento</em> de calefacción',
                  'Keep your family warm when temperatures drop. We repair, replace and maintain heating systems.',
                  'Mantenga a su familia cómoda cuando baja la temperatura. Reparamos, reemplazamos y damos mantenimiento a su calefacción.',
                  STD_TAGS, ('/assets/foto-calefaccion.webp', 1400, 931), 'Schedule service|Heating repair')
     + f'<section class="sec" id="repair"><div class="wrap"><div class="split"><div class="txt" data-r>'
       f'{tx("Repair, replacement &amp; maintenance", "Reparación, reemplazo y mantenimiento", "span", "class=\"eyebrow\"")}'
       f'{tx("Heat not working right?", "¿La calefacción no funciona bien?", "h2")}{tx("Call us if your heating system:", "Llámenos si su calefacción:", "p")}'
       + checks([('Does not turn on or does not heat enough', 'No prende o no calienta lo suficiente'), ('Gives off strange smells or noises', 'Da olores o ruidos extraños'),
                 ('Turns on and off often', 'Prende y apaga seguido'), ('Is raising your energy bill', 'Está subiendo su recibo de energía')])
       + f'{cta_pair("Schedule service|Heating repair")}</div>'
       + media('/assets/foto-mantenimiento.webp', 1300, 993, 'Hoses and a digital gauge connected to a unit during a check-up', 'Mangueras y medidor digital conectados a un equipo durante una revisión') + '</div>'
       f'<div style="margin-top:clamp(48px,7vw,72px)">'
       + feats([('wrench', 'Heating repair', 'Reparación de calefacción', 'We diagnose the problem and get the heat back on safely.', 'Diagnosticamos la falla y devolvemos la calefacción de forma segura.'),
                ('refresh', 'Heating replacement', 'Reemplazo de calefacción', 'A new, efficient heating system sized for your home. Free replacement estimates.', 'Un equipo nuevo y eficiente a la medida de su casa. Presupuesto de reemplazo gratis.'),
                ('clip', 'Heating maintenance', 'Mantenimiento de calefacción', 'A check-up before winter helps avoid surprises on the coldest days.', 'Una revisión antes del invierno ayuda a evitar sorpresas en los días más fríos.')])
       + '</div></div></section>'
     + band('No heat? <em>We can help</em>', '¿Sin calefacción? <em>Le ayudamos</em>', 'Call now or book online and we will confirm your appointment.', 'Llame ahora o agende en línea y le confirmamos la cita.', 'Schedule service|Heating repair')
     + schedule_section('Heating repair'))
    return page('/heating/', 'heat',
        ('Heating Repair, Replacement & Maintenance in Stafford & Houston | Air Energy', 'Reparación de calefacción en Stafford y Houston | Air Energy'),
        ('Heating repair, replacement and maintenance in Stafford, Houston and nearby cities. Free replacement estimates and financing. Call (713) 777-9000.',
         'Reparación, reemplazo y mantenimiento de calefacción en Stafford, Houston y alrededores. Presupuestos de reemplazo gratis y financiamiento.'),
        body, crumbs=[('Home', '/'), ('Heating', '/heating/')])

def iaq():
    body = (phero('Indoor Air Quality', 'Calidad del aire',
                  'Cleaner air <em>for your home</em>', 'Aire más limpio <em>para su hogar</em>',
                  'Air duct cleaning and replacement, air purification and dryer vent cleaning.',
                  'Limpieza y reemplazo de ductos, purificación del aire y limpieza de ductos de secadora.',
                  [('duct', 'Air ducts', 'Ductos de aire'), ('wind', 'Air purification', 'Purificación'), ('dryer', 'Dryer vents', 'Ductos de secadora')], None, 'Schedule service|Air duct cleaning or replacement')
     + f'<section class="sec" id="ducts"><div class="wrap"><div class="split"><div class="txt" data-r>'
       f'{tx("Air ducts", "Ductos de aire", "span", "class=\"eyebrow\"")}{tx("Air duct cleaning &amp; replacement", "Limpieza y reemplazo de ductos", "h2")}'
       f'{tx("Dust, debris and allergens build up inside ductwork over time. We clean your ducts and replace damaged ones so air reaches every room.", "Con el tiempo se acumulan polvo, suciedad y alérgenos dentro de los ductos. Los limpiamos y reemplazamos los dañados para que el aire llegue a cada cuarto.", "p")}'
       + checks([('Air duct cleaning', 'Limpieza de ductos'), ('Repair and replacement of damaged ductwork', 'Reparación y reemplazo de ductos dañados'), ('Better airflow to every room', 'Mejor flujo de aire en cada cuarto')])
       + f'<div class="cta"><a class="btn btn-blue" href="#schedule" data-pre="Schedule service|Air duct cleaning or replacement">{tx("Schedule duct service", "Agendar servicio de ductos")}{ic("arrow", "ico ico-go")}</a></div></div>'
       + media('/assets/foto-ductos.webp', 1182, 788, 'Flexible air ducts running along a ceiling', 'Ductos de aire flexibles a lo largo de un techo') + '</div></div></section>'
     + f'<section class="sec mist on-light" id="purification"><div class="wrap"><div class="split flip"><div class="txt" data-r>'
       f'{tx("Air purification", "Purificación del aire", "span", "class=\"eyebrow\"")}{tx("Breathe easier at home", "Respire mejor en casa", "h2")}'
       f'{tx("Air purification systems that work with your AC and heating to help reduce dust, allergens and odors.", "Sistemas de purificación que trabajan con su aire y calefacción para ayudar a reducir polvo, alérgenos y olores.", "p")}'
       + checks([('Systems that work with your HVAC', 'Sistemas que trabajan con su equipo'), ('A good option for homes with allergies or pets', 'Buena opción para casas con alergias o mascotas'), ('We recommend the right option for your home', 'Le recomendamos la opción correcta para su casa')])
       + f'<div class="cta"><a class="btn btn-blue" href="#schedule" data-pre="Schedule service|Air purification">{tx("Ask about air purification", "Preguntar por purificación")}{ic("arrow", "ico ico-go")}</a></div></div>'
       + media('/assets/foto-purificador.webp', 1149, 766, 'Air purifier in a bright room', 'Purificador de aire en una habitación luminosa') + '</div></div></section>'
     + f'<section class="sec" id="dryer-vent"><div class="wrap"><div class="split"><div class="txt" data-r>'
       f'{tx("Dryer vents", "Ductos de secadora", "span", "class=\"eyebrow\"")}{tx("Dryer vent cleaning", "Limpieza de ductos de secadora", "h2")}'
       f'{tx("Lint buildup makes your dryer work harder and is a fire risk. We clean the vent from the dryer all the way outside.", "La pelusa acumulada hace trabajar de más a su secadora y es un riesgo de incendio. Limpiamos el ducto desde la secadora hasta afuera.", "p")}'
       + checks([('Clothes take longer to dry', 'La ropa tarda más en secarse'), ('The dryer or laundry room gets very hot', 'La secadora o el cuarto de lavado se calientan mucho'), ('You notice a burning smell', 'Nota olor a quemado')])
       + f'<div class="cta"><a class="btn btn-blue" href="#schedule" data-pre="Schedule service|Dryer vent cleaning">{tx("Schedule dryer vent cleaning", "Agendar limpieza")}{ic("arrow", "ico ico-go")}</a></div></div>'
       + media('/assets/foto-secadora.webp', 1200, 799, 'Washer and dryer in a home laundry room', 'Lavadora y secadora en el cuarto de lavado de una casa') + '</div></div></section>'
     + band('Better air <em>starts here</em>', 'El aire limpio <em>empieza aquí</em>', 'Call us or book online for duct cleaning, air purification or dryer vent service.', 'Llámenos o agende en línea su limpieza de ductos, purificación o ducto de secadora.', 'Schedule service|Air duct cleaning or replacement')
     + schedule_section('Air duct cleaning or replacement'))
    return page('/indoor-air-quality/', 'iaq',
        ('Air Duct Cleaning, Air Purification & Dryer Vent Cleaning | Air Energy', 'Limpieza de ductos y purificación del aire | Air Energy'),
        ('Air duct cleaning and replacement, air purification and dryer vent cleaning in Stafford, Houston and nearby cities. Call (713) 777-9000.',
         'Limpieza y reemplazo de ductos, purificación del aire y limpieza de ductos de secadora en Stafford, Houston y alrededores.'),
        body, crumbs=[('Home', '/'), ('Indoor Air Quality', '/indoor-air-quality/')])

def commercial():
    body = (phero('Commercial HVAC', 'HVAC comercial',
                  'Commercial <em>HVAC</em> services', 'Servicios de <em>HVAC</em> comercial',
                  'Heating and air conditioning for businesses, apartment communities and property managers.',
                  'Aire acondicionado y calefacción para negocios, complejos de apartamentos y administradores de propiedades.',
                  [('building', 'Businesses', 'Negocios'), ('apt', 'Apartments', 'Apartamentos'), ('shield', 'Licensed TACLB84520', 'Licencia TACLB84520')],
                  ('/assets/foto-comercial.webp', 1400, 927), 'Schedule service|Commercial HVAC', ('Request service', 'Solicitar servicio'))
     + f'<section class="sec" id="services"><div class="wrap"><div class="split"><div class="txt" data-r>'
       f'{tx("Commercial services", "Servicios comerciales", "span", "class=\"eyebrow\"")}{tx("Keep your business comfortable", "Mantenga cómodo su negocio", "h2")}'
       f'{tx("Repair, replacement and maintenance for offices, stores, restaurants and other commercial buildings.", "Reparación, reemplazo y mantenimiento para oficinas, tiendas, restaurantes y otros edificios comerciales.", "p")}'
       + checks([('Rooftop and split systems', 'Equipos de techo y sistemas split'), ('Preventive maintenance', 'Mantenimiento preventivo'), ('Replacement and new installations', 'Reemplazos e instalaciones nuevas')])
       + f'<div class="cta"><a class="btn btn-blue" href="#schedule" data-pre="Schedule service|Commercial HVAC">{tx("Request commercial service", "Solicitar servicio comercial")}{ic("arrow", "ico ico-go")}</a></div></div>'
       + media('/assets/foto-comercial.webp', 1400, 927, 'Rooftop packaged HVAC unit on a commercial building', 'Unidad de HVAC comercial en el techo de un edificio') + '</div></div></section>'
     + f'<section class="sec mist on-light" id="property-management"><div class="wrap"><div class="split flip"><div class="txt" data-r>'
       f'{tx("Apartments &amp; property management", "Apartamentos y administración de propiedades", "span", "class=\"eyebrow\"")}{tx("One HVAC partner for all your units", "Un solo proveedor de HVAC para todas sus unidades", "h2")}'
       f'{tx("We work with apartment communities and property managers on repairs, maintenance and replacements across their units.", "Trabajamos con complejos de apartamentos y administradores de propiedades en reparaciones, mantenimiento y reemplazos de sus unidades.", "p")}'
       + checks([('Service for multiple units and properties', 'Servicio para varias unidades y propiedades'), ('Repairs, maintenance and replacements', 'Reparaciones, mantenimiento y reemplazos'), ('Clear communication with your team', 'Comunicación clara con su equipo')])
       + f'<div class="cta"><a class="btn btn-blue" href="#schedule" data-pre="Schedule service|Commercial HVAC">{tx("Talk to us about your properties", "Hablemos de sus propiedades")}{ic("arrow", "ico ico-go")}</a></div></div>'
       + media('/assets/foto-apartamentos.webp', 1200, 800, 'Apartment complex at dusk', 'Complejo de apartamentos al atardecer') + '</div></div></section>'
     + band('Manage a property? <em>Let’s talk</em>', '¿Administra una propiedad? <em>Hablemos</em>', 'Call us to set up service for your building or community.', 'Llámenos para coordinar el servicio de su edificio o complejo.', 'Schedule service|Commercial HVAC')
     + schedule_section('Commercial HVAC'))
    return page('/commercial/', 'com',
        ('Commercial HVAC, Apartments & Property Management | Air Energy', 'HVAC comercial, apartamentos y administración de propiedades | Air Energy'),
        ('Commercial HVAC repair, replacement and maintenance for businesses, apartment communities and property managers in the Houston area. Call (713) 777-9000.',
         'HVAC comercial para negocios, complejos de apartamentos y administradores de propiedades en el área de Houston.'),
        body, crumbs=[('Home', '/'), ('Commercial HVAC', '/commercial/')])

def financing():
    body = (phero('Financing', 'Financiamiento',
                  'Financing for your <em>new system</em>', 'Financiamiento para su <em>equipo nuevo</em>',
                  'Replace your air conditioning or heating system now and pay over time. Financing options are available for qualified customers.',
                  'Cambie su aire acondicionado o calefacción ahora y pague a plazos. Hay opciones de financiamiento para clientes que califiquen.',
                  [('tag', 'Free replacement estimates', 'Presupuestos de reemplazo gratis'), ('card', 'Monthly payment options', 'Opciones de pago mensual')], None,
                  'Free replacement estimate|AC replacement / new system', ('Get a free estimate', 'Pedir presupuesto gratis'))
     + f'<section class="sec"><div class="wrap"><div class="sec-head" data-r>{tx("How it works", "Cómo funciona", "span", "class=\"eyebrow\"")}'
       f'{tx("Three simple steps", "Tres pasos sencillos", "h2")}</div><ol class="steps">'
       f'<li data-r>{tx("Request a free estimate", "Pida un presupuesto gratis", "h3")}{tx("We visit your home and recommend the right system.", "Vamos a su casa y le recomendamos el equipo correcto.", "p")}</li>'
       f'<li data-r style="--i:1">{tx("Choose your system", "Elija su equipo", "h3")}{tx("Pick the option that fits your home and your budget.", "Escoja la opción que se ajusta a su casa y a su presupuesto.", "p")}</li>'
       f'<li data-r style="--i:2">{tx("Ask about financing", "Pregunte por financiamiento", "h3")}{tx("We explain the financing options and monthly payments available.", "Le explicamos las opciones de financiamiento y pagos mensuales disponibles.", "p")}</li>'
       f'</ol>{tx("Financing is subject to credit approval. Ask us for current terms.", "El financiamiento está sujeto a aprobación de crédito. Pregúntenos por las condiciones vigentes.", "p", "class=\"note\" style=\"margin-top:40px\"")}</div></section>'
     + band('Ready for a <em>new system?</em>', '¿Listo para un <em>equipo nuevo?</em>', 'Start with a free replacement estimate.', 'Empiece con un presupuesto de reemplazo gratis.', 'Free replacement estimate|AC replacement / new system')
     + schedule_section('AC replacement / new system', 'estimate'))
    return page('/financing/', 'fin',
        ('HVAC Financing · Free Replacement Estimates | Air Energy A/C & Heating', 'Financiamiento de equipos de aire y calefacción | Air Energy'),
        ('Financing options for new air conditioning and heating systems for qualified customers. Start with a free replacement estimate. Call (713) 777-9000.',
         'Opciones de financiamiento para equipos nuevos de aire acondicionado y calefacción. Empiece con un presupuesto de reemplazo gratis.'),
        body, crumbs=[('Home', '/'), ('Financing', '/financing/')])

def about():
    body = (phero('About Us', 'Sobre nosotros',
                  'Your trusted company for <em>30+ years</em>', 'Su compañía de confianza por <em>más de 30 años</em>',
                  'Air Energy A/C &amp; Heating has served homes and businesses in the Houston area for more than 30 years, from our office in Stafford, Texas.',
                  'Air Energy A/C &amp; Heating atiende hogares y negocios en el área de Houston desde hace más de 30 años, desde nuestra oficina en Stafford, Texas.',
                  [('shield', 'Texas License TACLB84520', 'Licencia de Texas TACLB84520'), ('award', 'BBB A+ Accredited', 'Acreditados BBB A+'), ('chat', 'English &amp; Spanish', 'Inglés y español')])
     + f'<section class="sec"><div class="wrap"><div class="split"><div class="txt" data-r>'
       f'{tx("About us", "Sobre nosotros", "span", "class=\"eyebrow\"")}{tx("Experience you can verify", "Experiencia que puede verificar", "h2")}'
       f'{tx("We are a Texas licensed air conditioning and heating company. Our customers count on us for honest answers and work done right.", "Somos una empresa de aire acondicionado y calefacción con licencia de Texas. Nuestros clientes cuentan con respuestas honestas y trabajo bien hecho.", "p")}'
       + checks([('More than 30 years in business', 'Más de 30 años en el mercado'), ('Texas licensed contractor, TACLB84520', 'Contratista con licencia de Texas, TACLB84520'),
                 ('BBB Accredited Business with an A+ rating since 1993', 'Empresa acreditada por el BBB con calificación A+ desde 1993'),
                 ('Residential and commercial service', 'Servicio residencial y comercial'), ('Service in English and Spanish', 'Atención en inglés y español')])
       + f'</div><div class="panel" data-r style="--i:1"><img src="/assets/mascota-420.webp" width="420" height="521" style="width:52%;filter:drop-shadow(0 24px 30px rgba(2,6,24,.6))" '
       f'{alt("Energ-E, the Air Energy mascot", "Energ-E, la mascota de Air Energy")} loading="lazy">{tx("Meet Energ-E", "Conozca a Energ-E", "span", "class=\"cap\"")}</div></div></div></section>'
     + trust_section() + areas_section() + schedule_section())
    return page('/about/', 'about',
        ('About Air Energy A/C & Heating · 30+ Years in Stafford & Houston', 'Sobre Air Energy A/C & Heating · Más de 30 años en Stafford y Houston'),
        ('Air Energy A/C & Heating: more than 30 years in business, Texas License TACLB84520, BBB A+ accredited since 1993. Office in Stafford, TX.',
         'Air Energy A/C & Heating: más de 30 años en el mercado, licencia de Texas TACLB84520, acreditados BBB A+ desde 1993. Oficina en Stafford, TX.'),
        body, crumbs=[('Home', '/'), ('About Us', '/about/')])

LANDINGS = [
 dict(slug='ac-repair', service='AC repair', request='service', img=('/assets/foto-reparacion.webp', 1300, 867),
      h1=('AC not cooling? <em>Expert AC repair</em> in Stafford &amp; Houston', '¿Su aire no enfría? <em>Reparación de A/C</em> en Stafford y Houston'),
      lead=('Licensed technicians, honest answers and repairs done right. Call now or book online.', 'Técnicos con licencia, respuestas honestas y reparaciones bien hechas. Llame ahora o agende en línea.'),
      title=('AC Repair in Stafford & Houston, TX · Call (713) 777-9000 | Air Energy', 'Reparación de aire acondicionado en Stafford y Houston | Air Energy'),
      checks=[('Not cooling or blowing warm air', 'No enfría o tira aire caliente'), ('Leaking water or frozen coils', 'Gotea agua o se congela'), ('Loud or unusual noises', 'Ruidos fuertes o extraños'), ('Will not turn on', 'No prende')]),
 dict(slug='heating-repair', service='Heating repair', request='service', img=('/assets/foto-calefaccion.webp', 1400, 931),
      h1=('No heat? <em>Heating repair</em> in Stafford &amp; Houston', '¿Sin calefacción? <em>Reparación de calefacción</em> en Stafford y Houston'),
      lead=('Get your heat back on with a licensed, BBB A+ rated team. Call now or book online.', 'Recupere su calefacción con un equipo con licencia y calificación A+ en el BBB. Llame ahora o agende en línea.'),
      title=('Heating Repair in Stafford & Houston, TX · Call (713) 777-9000 | Air Energy', 'Reparación de calefacción en Stafford y Houston | Air Energy'),
      checks=[('No heat or not enough heat', 'No calienta o calienta poco'), ('Strange smells or noises', 'Olores o ruidos extraños'), ('Turns on and off often', 'Prende y apaga seguido'), ('Higher energy bills', 'Recibos de energía más altos')]),
 dict(slug='ac-replacement', service='AC replacement / new system', request='estimate', img=('/assets/foto-instalacion.webp', 1024, 683),
      h1=('New AC system? Get a <em>free replacement estimate</em>', '¿Equipo nuevo de A/C? Pida un <em>presupuesto de reemplazo gratis</em>'),
      lead=('We visit your home, recommend the right system and explain your financing options. No cost, no pressure.', 'Vamos a su casa, le recomendamos el equipo correcto y le explicamos el financiamiento. Sin costo y sin presión.'),
      title=('AC Replacement · Free Estimates & Financing in Stafford & Houston | Air Energy', 'Reemplazo de aire acondicionado · Presupuesto gratis | Air Energy'),
      checks=[('Free in-home replacement estimate', 'Presupuesto de reemplazo gratis en su casa'), ('Systems sized for your home', 'Equipos a la medida de su casa'), ('Financing for qualified customers', 'Financiamiento para clientes que califiquen'), ('Professional installation', 'Instalación profesional')]),
 dict(slug='duct-cleaning', service='Air duct cleaning or replacement', request='service', img=('/assets/foto-mantenimiento.webp', 1300, 993),
      h1=('Professional <em>air duct cleaning</em> in Stafford &amp; Houston', '<em>Limpieza de ductos</em> profesional en Stafford y Houston'),
      lead=('Remove built-up dust and debris from your ductwork and help air flow to every room.', 'Quite el polvo y la suciedad acumulados en sus ductos y ayude a que el aire llegue a cada cuarto.'),
      title=('Air Duct Cleaning in Stafford & Houston, TX · Call (713) 777-9000 | Air Energy', 'Limpieza de ductos en Stafford y Houston | Air Energy'),
      checks=[('Air duct cleaning', 'Limpieza de ductos'), ('Damaged duct repair and replacement', 'Reparación y reemplazo de ductos dañados'), ('Dryer vent cleaning', 'Limpieza de ducto de secadora'), ('Air purification options', 'Opciones de purificación del aire')]),
]

def landing(L):
    pre = ('Free replacement estimate|' if L['request'] == 'estimate' else 'Schedule service|') + L['service']
    form_title = ('Get your free estimate', 'Pida su presupuesto gratis') if L['request'] == 'estimate' else ('Book your service', 'Agende su servicio')
    body = (f'<section class="lp-hero" id="schedule"><div class="hero-media"><img src="{L["img"][0]}" width="{L["img"][1]}" height="{L["img"][2]}" alt="" fetchpriority="high"></div>'
            f'<div class="wrap lp-grid"><div>{tx(*L["h1"], tag="h1")}{tx(*L["lead"], tag="p", attrs="class=\"lead\"")}'
            f'<div class="cta"><a class="btn btn-y" href="{TEL}">{ic("phone")}{tx("Call", "Llamar")}&nbsp;{PHONE}</a></div>'
            f'<ul class="lp-trust"><li>{ic("shield")}{tx("Texas License TACLB84520", "Licencia de Texas TACLB84520")}</li><li>{ic("award")}{tx("BBB A+ Accredited", "Acreditados BBB A+")}</li>'
            f'<li>{ic("cal")}{tx("30+ years in business", "Más de 30 años")}</li><li>{ic("chat")}{tx("English &amp; Spanish", "Inglés y español")}</li></ul></div>'
            f'{form_block(L["service"], L["request"], form_title)}</div></section>'
            f'<section class="sec"><div class="wrap"><div class="split"><div class="txt" data-r>'
            f'{tx("Why Air Energy", "Por qué Air Energy", "span", "class=\"eyebrow\"")}{tx("Your trusted company for 30+ years", "Su compañía de confianza por más de 30 años", "h2")}'
            + checks(L['checks']) +
            f'<div class="cta"><a class="btn btn-blue" href="#schedule" data-pre="{pre}">{tx(*form_title)}{ic("arrow", "ico ico-go")}</a></div></div>'
            + media(L['img'][0], L['img'][1], L['img'][2], 'Air Energy technician at work', 'Técnico de Air Energy trabajando') + '</div></div></section>'
            + trust_section(False)
            + band('Talk to a person <em>right now</em>', 'Hable con una persona <em>ahora mismo</em>', 'Call us and we will get you on the schedule.', 'Llámenos y le damos su cita.', pre))
    return page(f'/lp/{L["slug"]}/', None, L['title'],
                (L['lead'][0] + f' Call {PHONE}.', L['lead'][1] + f' Llame al {PHONE}.'), body, noindex=True, landing=True)

def thanks():
    body = (f'<section class="done"><div class="wrap"><img src="/assets/mascota-420.webp" width="420" height="521" alt="" loading="lazy">'
            f'{tx("Thank you! We received your request.", "¡Gracias! Recibimos su solicitud.", "h1")}'
            f'{tx("We will call you shortly to confirm. If it is urgent, call us now.", "Le llamaremos pronto para confirmar. Si es urgente, llámenos ahora.", "p")}'
            f'<div class="cta"><a class="btn btn-y" href="{TEL}">{ic("phone")}{tx("Call", "Llamar")}&nbsp;{PHONE}</a>'
            f'<a class="btn btn-ghost" href="/">{tx("Back to home", "Volver al inicio")}</a></div></div></section>')
    return page('/thank-you/', None, ('Thank you · Air Energy A/C & Heating', 'Gracias · Air Energy A/C & Heating'),
                ('We received your request and will contact you shortly.', 'Recibimos su solicitud y le contactaremos pronto.'), body, noindex=True, thanks=True)

def not_found():
    body = (f'<section class="done"><div class="wrap"><img src="/assets/mascota-420.webp" width="420" height="521" alt="" loading="lazy">'
            f'{tx("We could not find that page", "No encontramos esa página", "h1")}'
            f'{tx("It may have moved. Go back to the home page or call us.", "Puede que se haya movido. Vuelva al inicio o llámenos.", "p")}'
            f'<div class="cta"><a class="btn btn-y" href="/">{tx("Go to home page", "Ir al inicio")}</a>'
            f'<a class="btn btn-ghost" href="{TEL}">{ic("phone")}{PHONE}</a></div></div></section>')
    return page('/404.html', None, ('Page not found · Air Energy A/C & Heating', 'Página no encontrada · Air Energy A/C & Heating'),
                ('Page not found.', 'Página no encontrada.'), body, noindex=True)

VERSION = '20261203b'

if __name__ == '__main__':
    public = [home(), ac(), heating(), iaq(), commercial(), financing(), about()]
    for L in LANDINGS:
        landing(L)
    thanks(); not_found()
    with open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for p in public:
            f.write(f'  <url><loc>{SITE}{p}</loc><changefreq>monthly</changefreq><priority>{"1.0" if p == "/" else "0.8"}</priority></url>\n')
        f.write('</urlset>\n')
    print('built', len(public), 'pages +', len(LANDINGS), 'landing pages + thank-you + 404')
