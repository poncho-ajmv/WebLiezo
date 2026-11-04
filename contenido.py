# -*- coding: utf-8 -*-
"""Todo el texto del sitio. Es el único archivo que hay que tocar para cambiar copy."""

REPO = 'https://github.com/poncho-ajmv/Lienzo'
RELEASES = REPO + '/releases'
# La versión no se muestra en ninguna parte: los enlaces y los pesos salen
# del último release de GitHub, así que publicar una nueva no obliga a tocar el sitio.
BASE = 'https://lienzo.surge.sh'       # dominio final: cambiar antes de publicar

# Los seis colores del lápiz, tomados de la paleta del logo.
COLORES_LAPIZ = ['#0d1826', '#2f6fbf', '#e05038', '#f2a72c', '#3f8f63', '#7fd0f5']

# (archivo, nombre, color de la familia)
TEMAS = [
    ('win10',  'Win 10',  '#0078d7'),
    ('win11',  'Win 11',  '#005fb8'),
    ('win7',   'Win 7',   '#2e8fdc'),
    ('winxp',  'XP',      '#0a246a'),
    ('macos',  'macOS',   '#007aff'),
    ('gnome',  'GNOME',   '#3584e4'),
    ('kde',    'KDE',     '#3daee9'),
    ('lienzo', 'Lienzo',  '#0d1826'),
    ('2077',   '2077',    '#00e5ff'),
    ('sw',     'SW',      '#c93b18'),
]

# Los tres recortes del producto de la sección de funciones.
# (imagen, alt, título, texto)
INSTRUMENTOS = {
 'en': [
  ('tools', 'The tool group: pencil, fill, text, eraser, line, zoom, and the brush picker', 'Tools',
   'Pencil, brush and eraser with a width slider. Marquee or lasso selection with eight-grip resize. Text in real fonts.'),
  ('formas', 'Part of the shape gallery: lines, rectangles, arrows, stars, speech bubbles', 'Seventy-three shapes',
   'Every one draws its own icon from the same list of points it draws with. Nine brushes, outline and fill.'),
  ('colores', 'The color palette, with a row of custom slots', 'Colors and files',
   'The full palette plus ten slots of your own. Opens PNG, JPEG, BMP, GIF, TIFF and ICO; saves every format except ICO.'),
 ],
 'es': [
  ('tools', 'El grupo de herramientas: lápiz, relleno, texto, borrador, línea, lupa y el selector de pinceles', 'Herramientas',
   'Lápiz, pincel y borrador con grosor ajustable. Selección rectangular o libre con estirado por ocho manijas. Texto con fuentes de verdad.'),
  ('formas', 'Parte de la galería de formas: líneas, rectángulos, flechas, estrellas, globos de diálogo', 'Setenta y tres formas',
   'Cada una dibuja su icono con la misma lista de puntos con la que dibuja. Nueve pinceles, contorno y relleno.'),
  ('colores', 'La paleta de colores, con la fila de espacios propios', 'Colores y archivos',
   'La paleta completa más diez espacios propios. Abre PNG, JPEG, BMP, GIF, TIFF e ICO; guarda todos excepto ICO.'),
 ],
}

# (marca, clave del sistema, nombre, subtítulo, clave instalable, archivo, clave portable, archivo)
SISTEMAS = {
 'en': [
  ('windows', 'windows', 'Windows', '10 / 11 · x86_64',      'win-setup', 'Setup.exe', 'win-zip',   'ZIP'),
  ('linux',   'linux',   'Linux',   'x86_64 · glibc 2.35+',  'linux-deb', 'DEB',       'linux-app', 'AppImage'),
  ('apple',   'macos',   'macOS',   '11+ · Apple Silicon',   'mac-dmg',   'DMG',       'mac-zip',   'ZIP'),
 ],
 'es': [
  ('windows', 'windows', 'Windows', '10 / 11 · x86_64',      'win-setup', 'Setup.exe', 'win-zip',   'ZIP'),
  ('linux',   'linux',   'Linux',   'x86_64 · glibc 2.35+',  'linux-deb', 'DEB',       'linux-app', 'AppImage'),
  ('apple',   'macos',   'macOS',   '11+ · Apple Silicon',   'mac-dmg',   'DMG',       'mac-zip',   'ZIP'),
 ],
}

TEXTOS = {
'en': {
  'lang_other': ('es/', 'es', 'Español'),
  'title': 'Lienzo — Free Paint Alternative for Windows, macOS and Linux',
  'desc': 'A free Paint-inspired image editor with 20 themes and familiar tools. Download for '
          'Windows, macOS, or Linux. Open source under the MIT license.',
  'og_alt': 'Lienzo desktop image editor with its Windows 10-inspired theme',
  'nav': [('#download', 'Download'), ('#faq', 'Questions')],
  'lang_code': 'EN', 'mode_label': 'Switch between light and dark',

  'ver': 'Free · MIT · Rust',
  'h1': 'A simple Paint-inspired editor for Windows, macOS, and Linux.',
  'lead': 'Familiar drawing tools, a native desktop app, and 20 themes—from Windows XP to macOS.',
  'cta': 'Download', 'cta_src': 'View on GitHub',

  'pencil': 'Pencil', 'on': 'On', 'off': 'Off', 'clear': 'Clear',
  'min': 'Minimize', 'max': 'Expand',
  'hint': 'Draw anywhere on this page',

  'themes_h': 'Twenty themes, ten families.',
  'themes_p': 'Not just colors — the toolbar moves too: a ribbon on top, a rail on the side, a floating console.',
  'alt': 'Lienzo with the {name} theme',
  'light': 'Light', 'dark': 'Dark',

  'features_h': 'Features',
  'built': 'Written in Rust with egui. One native binary — no runtime, nothing to configure.',

  'dl_h': 'Get Lienzo',
  'dl_intro': 'Looking for a simple Paint alternative? Download native builds for Windows 10/11, macOS 11+ (Apple Silicon), and Linux x86_64 (glibc 2.35+). Windows and macOS have been tested; Linux packages still need validation on a real desktop distribution. Free, open source, and MIT-licensed.',
  'yours': 'Your system',
  'instalable': 'Installable', 'portable': 'Portable',
  'dl_fine': 'Checksums in {sums}. Not signed yet, so Windows SmartScreen and macOS Gatekeeper may warn on first launch.',

  'faq_h': 'Common questions',
  'guide_link': 'Installation guide →',
  'requirements_h': 'System requirements',
  'steps_h': 'Download and install',
  'guide_releases': 'Open latest release',
  'guide_home': 'Back to Lienzo',
  'guide_badge': 'Free · MIT · Rust',

  'foot': 'MIT · poncho-ajmv', 'foot_src': 'GitHub', 'foot_rel': 'Releases',
},
'es': {
  'lang_other': ('../', 'en', 'English'),
  'title': 'Lienzo — alternativa libre a Paint para Windows, macOS y Linux',
  'desc': 'Editor de escritorio gratuito inspirado en Paint, con 20 temas y herramientas conocidas. '
          'Descargalo para Windows, macOS o Linux. Código abierto y licencia MIT.',
  'og_alt': 'Lienzo, editor de imágenes de escritorio con el tema inspirado en Windows 10',
  'nav': [('#download', 'Descargas'), ('#faq', 'Preguntas')],
  'lang_code': 'ES', 'mode_label': 'Cambiar entre claro y oscuro',

  'ver': 'Libre · MIT · Rust',
  'h1': 'Un editor sencillo inspirado en Paint para Windows, macOS y Linux.',
  'lead': 'Herramientas familiares, una aplicación nativa de escritorio y 20 temas, desde Windows XP hasta macOS.',
  'cta': 'Descargar', 'cta_src': 'Ver en GitHub',

  'pencil': 'Lápiz', 'on': 'On', 'off': 'Off', 'clear': 'Borrar',
  'min': 'Minimizar', 'max': 'Ampliar',
  'hint': 'Dibujá en cualquier parte de esta página',

  'themes_h': 'Veinte temas, diez familias.',
  'themes_p': 'No sólo los colores — la barra también se mueve: una cinta arriba, un riel al costado, una consola flotante.',
  'alt': 'Lienzo con el tema {name}',
  'light': 'Claro', 'dark': 'Oscuro',

  'features_h': 'Funciones',
  'built': 'Escrito en Rust con egui. Un ejecutable nativo — sin runtime, nada que configurar.',

  'dl_h': 'Descargar Lienzo',
  'dl_intro': '¿Buscás una alternativa sencilla a Paint? Descargá versiones nativas para Windows 10/11, macOS 11+ (Apple Silicon) y Linux x86_64 (glibc 2.35+). Probado en Windows y macOS; los paquetes de Linux aún requieren validación en una distribución real. Gratis, de código abierto y con licencia MIT.',
  'yours': 'Tu sistema',
  'instalable': 'Instalable', 'portable': 'Portable',
  'dl_fine': 'Sumas de verificación en {sums}. Todavía sin firma comercial, así que Windows SmartScreen y macOS Gatekeeper pueden avisar la primera vez.',

  'faq_h': 'Preguntas frecuentes',
  'guide_link': 'Guía de instalación →',
  'requirements_h': 'Requisitos del sistema',
  'steps_h': 'Descarga e instalación',
  'guide_releases': 'Abrir la última versión',
  'guide_home': 'Volver a Lienzo',
  'guide_badge': 'Gratis · MIT · Rust',

  'foot': 'MIT · poncho-ajmv', 'foot_src': 'GitHub', 'foot_rel': 'Releases',
},
}

TEXTOS['en'].update({'status_h': 'Project status', 'status_pre': 'Last change', 'status_all': 'All releases →'})
TEXTOS['es'].update({'status_h': 'El estado del proyecto', 'status_pre': 'Último cambio', 'status_all': 'Todos los releases →'})

HECHOS = {
 'en': [
  ('Native', 'Written in Rust with egui. One executable — no runtime, nothing to configure.'),
  ('No network', 'No account, no internet, no telemetry. It opens and saves on your disk.'),
  ('Ten languages', 'Spanish, English, Portuguese, French, German, Italian, Russian, Polish, Turkish and Dutch.'),
 ],
 'es': [
  ('Nativo', 'Escrito en Rust con egui. Un ejecutable, sin runtime ni nada que configurar.'),
  ('Sin red', 'No pide cuenta, no se conecta a internet y no manda telemetría. Abre y guarda en tu disco.'),
  ('Diez idiomas', 'Español, inglés, portugués, francés, alemán, italiano, ruso, polaco, turco y neerlandés.'),
 ],
}

FOOT_LINKS = {
 'en': [
  (REPO, 'Code'),
  (RELEASES, 'Releases'),
  (REPO + '/issues', 'Report an issue'),
  (REPO + '/blob/main/.github/SECURITY.md', 'Security'),
  (REPO + '/blob/main/LICENSE', 'License'),
 ],
 'es': [
  (REPO, 'Código'),
  (RELEASES, 'Releases'),
  (REPO + '/issues', 'Reportar un problema'),
  (REPO + '/blob/main/.github/SECURITY.md', 'Seguridad'),
  (REPO + '/blob/main/LICENSE', 'Licencia'),
 ],
}

FAQS = {
 'en': [
  ('Is Lienzo a free Paint alternative?',
   'Yes. Lienzo is free and MIT-licensed. It is a native desktop image editor with familiar drawing tools and 20 themes; no subscription or account is needed.'),
  ('Does Lienzo run on Linux?',
   'Linux builds are available for x86_64 systems using glibc 2.35 or later, as a DEB or AppImage. The packages compile, but validation on a real Linux desktop distribution is still pending.'),
  ('How do I install Lienzo on macOS?',
   'Use the DMG on macOS 11 or later with Apple Silicon, then drag Lienzo into Applications. The app is not commercially signed, so Gatekeeper may show a warning on first launch.'),
 ],
 'es': [
  ('¿Lienzo es una alternativa gratuita a Paint?',
   'Sí. Lienzo es gratis y tiene licencia MIT. Es un editor nativo de escritorio con herramientas conocidas y 20 temas; no requiere cuenta ni suscripción.'),
  ('¿Lienzo funciona en Linux?',
   'Hay paquetes DEB y AppImage para Linux x86_64 con glibc 2.35 o superior. Los paquetes compilan, pero todavía falta validarlos en una distribución de escritorio real.'),
  ('¿Cómo instalo Lienzo en macOS?',
   'Usá el DMG en macOS 11 o superior con Apple Silicon y arrastrá Lienzo a Aplicaciones. La app no tiene firma comercial y Gatekeeper podría mostrar un aviso al abrirla por primera vez.'),
 ],
}

GUIDE_ROUTES = {
 'en': {
  'windows': 'install/windows/',
  'macos': 'install/macos/',
  'linux': 'install/linux/',
 },
 'es': {
  'windows': 'es/instalar/windows/',
  'macos': 'es/instalar/macos/',
  'linux': 'es/instalar/linux/',
 },
}

GUIDE_COPY = {
 'en': {
  'windows': {
   'title': 'Download Lienzo for Windows | Free Paint Alternative',
   'description': 'Install Lienzo on Windows 10 or 11. Choose the standard installer or portable ZIP for this free, Paint-inspired image editor.',
   'heading': 'Install Lienzo on Windows',
   'intro': 'Get the Windows desktop build for Windows 10 or 11 on 64-bit PCs.',
   'requirements': ['Windows 10 or 11, x86_64.', 'Choose Setup.exe for a system installation or ZIP for the portable version.'],
   'steps': ['Open the latest Lienzo release on GitHub.', 'Download the Windows Setup.exe installer or the portable Windows ZIP.', 'Run Setup.exe and follow the installer, or extract the ZIP and launch Lienzo.exe.'],
   'note': 'The Windows packages are unsigned. SmartScreen may show a warning the first time you open the app. SHA-256 checksums are available with each release.',
  },
  'macos': {
   'title': 'Download Lienzo for macOS | Free Paint Alternative',
   'description': 'Install Lienzo on macOS 11 or newer with Apple Silicon. Download the DMG or portable ZIP for this free, Paint-inspired image editor.',
   'heading': 'Install Lienzo on macOS',
   'intro': 'Get the native desktop build for Apple Silicon Macs running macOS 11 or newer.',
   'requirements': ['macOS 11 or newer.', 'Apple Silicon (ARM64). The current release does not include an Intel Mac build.'],
   'steps': ['Open the latest Lienzo release on GitHub.', 'Download the macOS DMG or ZIP.', 'For the DMG, open it and drag Lienzo.app into Applications. The ZIP contains the app bundle.'],
   'note': 'The macOS app is not commercially signed. Gatekeeper may show a warning the first time you open it. SHA-256 checksums are available with each release.',
  },
  'linux': {
   'title': 'Download Lienzo for Linux | Free Paint Alternative',
   'description': 'Get Lienzo for Linux x86_64 as a DEB or AppImage. Check the glibc requirement and current Linux validation status before installing.',
   'heading': 'Install Lienzo on Linux',
   'intro': 'Linux builds are available for x86_64 desktop systems using glibc 2.35 or newer.',
   'requirements': ['Linux x86_64 with glibc 2.35 or newer.', 'The packages target X11 or Wayland desktops.'],
   'steps': ['Open the latest Lienzo release on GitHub.', 'Choose the DEB package for Debian or Ubuntu, or download the portable AppImage.', 'Install the DEB with your distribution’s package installer. For the AppImage, mark the file as executable in its properties, then launch it.'],
   'note': 'The Linux packages compile, but testing on a real desktop distribution is still pending. SHA-256 checksums are available with each release.',
  },
 },
 'es': {
  'windows': {
   'title': 'Descargar Lienzo para Windows | Alternativa libre a Paint',
   'description': 'Instalá Lienzo en Windows 10 u 11. Elegí el instalador o el ZIP portable para este editor gratuito inspirado en Paint.',
   'heading': 'Instalar Lienzo en Windows',
   'intro': 'Descargá la versión de escritorio para Windows 10 u 11 en equipos de 64 bits.',
   'requirements': ['Windows 10 u 11, x86_64.', 'Elegí Setup.exe para instalarlo o ZIP para usar la versión portable.'],
   'steps': ['Abrí la última versión de Lienzo en GitHub Releases.', 'Descargá el instalador Setup.exe o el ZIP portable para Windows.', 'Ejecutá Setup.exe y seguí el instalador, o extraé el ZIP y abrí Lienzo.exe.'],
   'note': 'Los paquetes de Windows no tienen firma comercial. SmartScreen podría mostrar un aviso la primera vez. Cada versión incluye sumas SHA-256.',
  },
  'macos': {
   'title': 'Descargar Lienzo para macOS | Alternativa libre a Paint',
   'description': 'Instalá Lienzo en macOS 11 o superior con Apple Silicon. Descargá el DMG o ZIP de este editor gratuito inspirado en Paint.',
   'heading': 'Instalar Lienzo en macOS',
   'intro': 'Descargá la versión nativa para equipos Mac con Apple Silicon y macOS 11 o superior.',
   'requirements': ['macOS 11 o superior.', 'Apple Silicon (ARM64). La versión actual no incluye un paquete para Mac Intel.'],
   'steps': ['Abrí la última versión de Lienzo en GitHub Releases.', 'Descargá el DMG o ZIP para macOS.', 'Si elegiste el DMG, abrilo y arrastrá Lienzo.app a Aplicaciones. El ZIP contiene la app.'],
   'note': 'La app de macOS no tiene firma comercial. Gatekeeper podría mostrar un aviso la primera vez. Cada versión incluye sumas SHA-256.',
  },
  'linux': {
   'title': 'Descargar Lienzo para Linux | Alternativa libre a Paint',
   'description': 'Descargá Lienzo para Linux x86_64 como DEB o AppImage. Revisá el requisito de glibc y el estado de validación antes de instalar.',
   'heading': 'Instalar Lienzo en Linux',
   'intro': 'Hay versiones para escritorios Linux x86_64 con glibc 2.35 o superior.',
   'requirements': ['Linux x86_64 con glibc 2.35 o superior.', 'Los paquetes están preparados para escritorios X11 o Wayland.'],
   'steps': ['Abrí la última versión de Lienzo en GitHub Releases.', 'Elegí el paquete DEB para Debian o Ubuntu, o descargá el AppImage portable.', 'Instalá el DEB con el gestor de paquetes de tu distribución. Para el AppImage, marcá el archivo como ejecutable desde sus propiedades y abrilo.'],
   'note': 'Los paquetes de Linux compilan, pero todavía falta probarlos en una distribución de escritorio real. Cada versión incluye sumas SHA-256.',
  },
 },
}
