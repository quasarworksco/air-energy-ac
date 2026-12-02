# Air Energy AC · sitio web de DGP Global Group

Este repositorio es el sitio web de **Air Energy AC** (cliente: Moya Company). Lo publica GitHub Pages desde la rama `main`.

## Antes de escribir código: pregunta lo que falte
Haz estas preguntas **en un solo mensaje** y espera la respuesta. No inventes datos de contacto ni de la empresa.
1. **Estilo visual:** ¿glassmorphism, minimalista, oscuro tecnológico, elegante/lujo, corporativo, colorido u otro?
2. **Página de ejemplo:** ¿hay algún sitio de referencia que le guste al cliente? (si da enlaces, revísalos y toma ideas de estructura, no copies diseño ni textos)
3. **Contacto:** correo, teléfono, WhatsApp, dirección y horario (solo lo que exista).
4. **Redes sociales:** Instagram, Facebook, TikTok, LinkedIn, YouTube, Google Business (solo las que tenga).
5. **Servicios o productos** principales, y la ciudad o zona que atiende.
6. **Idiomas:** ¿solo español, solo inglés o bilingüe ES/EN con botón para cambiar?

## Datos que ya tenemos
- **Empresa:** Air Energy AC
- **Rubro / qué hace:** Aire Acondicionado
- **Estilo visual:** _pendiente: pregúntalo antes de diseñar_
- **Página de ejemplo:** _pendiente: pregúntalo antes de diseñar_
- **Correo:** airenergyac@gmail.com
- **Teléfono principal:** (713) 777-9000 (brief 2027 del cliente)
- **WhatsApp:** +1 (281) 302-9085
- **Dirección:** 13955 Murphy Rd, Suite 214, Stafford, TX 77477
- **Correo público:** info@airenergyac.com (el formulario sigue llegando a airenergyac@gmail.com)
- **Redes sociales:** _pendiente: pregúntalo antes de diseñar_
- **Idiomas:** _pendiente: pregúntalo antes de diseñar_
- **Notas:** _pendiente: pregúntalo antes de diseñar_
- **Logo:** `assets/logo.jpg`

## Skills de diseño instaladas (úsalas)
Este repositorio trae en `.claude/skills/` el kit de diseño de DGP. Úsalo en este orden:
1. **impeccable** → empieza con `/impeccable init`: hace las preguntas del negocio (para quién es, qué necesita lograr) y guarda PRODUCT.md. Junta esas preguntas con las de arriba en una sola ronda.
2. **ui-ux-pro-max** → busca el estilo, la paleta, las fuentes y los íconos recomendados para este tipo de negocio antes de decidir el diseño.
3. **frontend-design** y **taste-skill** → dirección visual distintiva, sin plantillas genéricas ni "AI slop".
4. **animate / improve-animations / choreograph** (Emil Kowalski) → animaciones con propósito, suaves y rápidas.
5. Antes de entregar: `/impeccable critique`, `/impeccable audit` y **review-animations**; corrige lo que salga P0/P1.

## Reglas de diseño (obligatorias)
- **Diseño premium basado en el logo:** saca la paleta de colores, el estilo y la personalidad del logo (`assets/logo.jpg`). El sitio debe sentirse hecho a la medida de esa marca.
- **Sin emojis.** Solo **iconos SVG** (inline o de una librería de iconos), consistentes en estilo y grosor.
- Tipografías de Google Fonts que combinen con la marca; jerarquía clara y mucho aire.
- **Mobile first:** perfecto en celular (botones grandes, nada se sale de la pantalla) y en escritorio.
- Animaciones suaves y discretas (aparecer al hacer scroll, hover); respeta `prefers-reduced-motion`.
- Botón flotante de **WhatsApp** y llamadas a la acción claras (cotizar, llamar, escribir) si hay contacto.
- **SEO básico:** `<title>`, meta description, Open Graph con imagen, favicon a partir del logo, `lang` correcto, textos alternativos en las imágenes, datos estructurados LocalBusiness si hay dirección o teléfono.
- Rendimiento: imágenes optimizadas (webp), carga diferida, sin librerías pesadas innecesarias.
- Nunca pidas ni muestres datos sensibles (SSN, ITIN, documentos de identidad) en formularios.
- Pie de página: © año, nombre de la empresa y "Diseñado por DGP Global Group" con enlace a https://dgpglobalgroup.com

## Cómo trabajar
- El sitio tiene varias páginas (brief 2027). **No edites los HTML a mano:** se generan con `python3 _src/build.py` (textos EN/ES, menú, formulario, landing pages, sitemap). Estilos en `assets/site.css`, comportamiento en `assets/site.js`, IDs de GA4 / Google Ads en `assets/tracking.js`.
- Landing pages de anuncios en `/lp/...` (noindex, sin menú). El formulario redirige a `/thank-you/`, donde se cuenta la conversión.
- Cuando termines, haz commit y push a `main`: GitHub Pages publica solo.

## Página de entrega (/entrega) — cuando el sitio esté listo
Cuando el cliente apruebe el sitio (o te digan "ya está listo"), crea `entrega/index.html` (se ve en `/entrega`). Es la página que DGP le muestra al cliente para entregarle su web:
- Mismo diseño premium y colores de la marca del sitio, sin emojis (solo iconos SVG), perfecta en celular. En el idioma del sitio (si es bilingüe, con botón ES/EN).
- `<meta name="robots" content="noindex">` y que **no** aparezca en el menú ni en el sitemap del sitio.
- Contenido:
  1. Título tipo "Tu sitio web está listo" con el logo y un botón grande para abrir el sitio.
  2. Qué se entregó: las páginas y secciones del sitio, y las funciones (botón de WhatsApp, formulario, idiomas, galería, etc.).
  3. Lo que ya queda listo: candado de seguridad (https), adaptado a celular, SEO básico para Google (título, descripción, sitemap), favicon y vista previa al compartir en WhatsApp/redes.
  4. Un **código QR** que lleve al sitio (generado en la página, para imprimir o compartir) y un botón "Copiar enlace".
  5. Próximos pasos recomendados: compartir el enlace en sus redes y en la bio de Instagram, agregarlo a su perfil de Google Business, y pedir reseñas a sus clientes.
  6. Soporte: "¿Cambios o dudas? Escríbenos" con WhatsApp +1 (239) 823-1738 (https://wa.me/12398231738) y info@dgpglobalgroup.com.
  7. Un botón "Déjanos tu reseña en Google" → https://g.page/r/CbcyuFX7hqvuEAI/review
  8. Pie: "Diseñado por DGP Global Group" con enlace a https://dgpglobalgroup.com
- Haz commit y push a `main`, y responde con el enlace final de `/entrega`.
