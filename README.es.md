# WebLienzo

*[Read in English](README.md)*

Este repositorio contiene únicamente el **sitio web oficial** de
[Lienzo](https://github.com/poncho-ajmv/Lienzo), un Paint libre para Windows,
Linux y macOS. El código de la aplicación de escritorio vive en el repositorio
[poncho-ajmv/Lienzo](https://github.com/poncho-ajmv/Lienzo).

**Sitio publicado:** [lienzo.surge.sh](https://lienzo.surge.sh/)

Es un sitio estático bilingüe (español e inglés) generado por un script de
Python, sin dependencias ni runtime. Los enlaces de descarga y el historial de
versiones se consultan directamente desde los releases de Lienzo en GitHub, por
lo que una versión nueva aparece sin modificar este repositorio.

---

## Uso

```bash
git clone https://github.com/poncho-ajmv/WebLiezo
cd WebLiezo

./probar.sh          # construye dist/ y lo abre en el navegador
python3 build.py     # solo construir -> dist/
npx surge dist lienzo.surge.sh  # publicar manualmente en el dominio oficial
```

`probar.sh` corre `build.py` y sirve `dist/` en `http://localhost:8000` (inglés) y `/es/` (español).

| Comando | Para qué |
|---|---|
| `python3 build.py` | Genera `dist/`: inicio EN/ES, seis guías de instalación, sitemap y estáticos. |
| `./probar.sh` | Construye y sirve en local. |
| `npx surge dist lienzo.surge.sh` | Publica manualmente en el dominio oficial. |

Para cambiar textos, temas o enlaces se toca **solo `contenido.py`**.

---

## Requisitos

| | Versión | Por qué |
|---|---|---|
| **Python** | **3.8+** | Solo biblioteca estándar; no hay `requirements.txt`. |
| **Node** (opcional) | cualquiera | Solo para `npx surge` al publicar. |

---

## Arquitectura (Modelo C4)

Diagramas en Mermaid — GitHub los dibuja solo, sin instalar nada.

### Nivel 1 — Contexto

```mermaid
C4Context
  title Nivel 1 - Contexto · WebLienzo
  Person(visita, "Visitante", "Descarga Lienzo, mira temas y versiones")
  Person(autor, "Autor", "Edita el copy y publica")
  System(sitio, "WebLienzo", "Landing bilingue estatica de Lienzo")
  System_Ext(gh, "GitHub API", "Releases y datos del repo")
  System_Ext(host, "Hosting estatico", "surge.sh o GitHub Pages")
  Rel(visita, sitio, "Navega", "HTTPS")
  Rel(sitio, gh, "Consulta releases", "REST/HTTPS")
  Rel(autor, sitio, "Genera con build.py")
  Rel(sitio, host, "Se publica en")
```

### Nivel 2 — Contenedores

```mermaid
C4Container
  title Nivel 2 - Contenedores · WebLienzo
  Person(visita, "Visitante", "")
  System_Boundary(sitio, "WebLienzo") {
    Container(gen, "Generador", "Python stdlib", "build.py convierte el contenido en HTML")
    Container(estatico, "Sitio estatico", "HTML y CSS", "Inicio EN/ES y seis guias de instalacion")
    Container(runtime, "Runtime del navegador", "JavaScript", "Lapiz, temas y descargas en vivo")
  }
  System_Ext(gh, "GitHub API", "")
  Rel(visita, estatico, "Abre", "HTTPS")
  Rel(gen, estatico, "Genera")
  Rel(estatico, runtime, "Carga app.js")
  Rel(runtime, gh, "Pide releases", "REST/HTTPS")
```

### Nivel 3 — Componentes (el generador)

```mermaid
C4Component
  title Nivel 3 - Componentes · Generador
  Container(estatico, "Sitio estatico", "HTML/CSS/JS", "dist/")
  Container_Boundary(gen, "Generador") {
    Component(build, "build.py", "build.py", "Plantillas HTML, SEO y generacion de paginas")
    Component(cont, "Contenido", "contenido.py", "Textos EN/ES, temas, plataformas y guias")
    Component(fig, "Figuras", "figuras.py", "SVG de las secciones")
    Component(ico, "Iconos", "icons.py", "SVG de sol y luna")
    Component(mar, "Marcas", "marcas.py", "SVG de logos de SO y GitHub")
  }
  Rel(build, cont, "Lee textos y datos")
  Rel(build, fig, "Inserta figuras")
  Rel(build, ico, "Inserta iconos")
  Rel(build, mar, "Inserta marcas")
  Rel(build, estatico, "Escribe")
```

---

## Qué NO viene en el repositorio

| Carpeta / archivo | Qué es | Cómo aparece |
|---|---|---|
| `dist/` | El sitio generado. No editar a mano. | `python3 build.py` |
| `__pycache__/` | Caché de Python | Se crea al ejecutar |
| `_mockup/` | Maquetas de diseño (borradores) | Gitignored |

---

## Estructura del proyecto

```
WebLienzo/
├── build.py          Plantillas HTML, SEO y generacion de paginas
├── contenido.py      Textos EN/ES, temas, enlaces y guias de instalacion
├── figuras.py        SVG de las secciones
├── icons.py          SVG de iconos (sol/luna)
├── marcas.py         SVG de logos de SO y GitHub
├── probar.sh         Construye y sirve en local
├── assets/
│   ├── styles.css    Estilos; la paleta sale del logo
│   ├── app.js        Lapiz, temas, descargas en vivo, deteccion de idioma
│   ├── img/          Logo y las veinte capturas (-l claro, -d oscuro)
│   └── fonts/        Instrument Sans y Silkscreen, autoalojadas
└── dist/             Generado (gitignored)
```

---

## Antes de publicar

Cambiá `BASE` en `contenido.py` si el dominio no va a ser `lienzo.surge.sh`: de ahí salen el `canonical`, los `hreflang` y el `sitemap`.

---

## Idiomas

El sitio se genera en inglés (`/`) y español (`/es/`), con guías de instalación para cada sistema en ambos idiomas. La raíz detecta el idioma del navegador y redirige a `/es/` cuando está en español. Para agregar un idioma, traducí `TEXTOS`, `FAQS` y `GUIDE_COPY` en `contenido.py`, definí sus rutas en `GUIDE_ROUTES` y sumá la página de inicio en `main()` de `build.py`.

---

## Despliegue

**Local:** `./probar.sh`

**Producción manual:** `python3 build.py && npx surge dist lienzo.surge.sh`

**Producción automática:** [`.github/workflows/deploy.yml`](.github/workflows/deploy.yml)
construye y publica el sitio en Surge después de cada `push` a `main`. También
se puede ejecutar manualmente desde la pestaña Actions.

El repositorio de GitHub necesita un secreto de Actions llamado `SURGE_TOKEN`.
Para limitarlo únicamente a este sitio, se puede crear con:

```bash
npx surge tokens add --domain lienzo.surge.sh -m "github actions"
```

El valor devuelto se guarda en **Settings → Secrets and variables → Actions →
New repository secret** con el nombre `SURGE_TOKEN`.

---

## Estado del proyecto

**Funciona y está verificado**

- Generación del inicio bilingüe y seis guías de instalación localizadas.
- Títulos, descripciones, enlaces de idioma, vista social y sitemap por ruta.
- Descargas y historial de versiones en vivo desde el último release de GitHub.
- Lápiz sobre toda la página, temas claro/oscuro y veinte capturas.
- Detección automática del idioma del navegador.
- Publicación automática en Surge mediante GitHub Actions.

---

## Licencia

MIT · poncho-ajmv
