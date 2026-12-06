"""Tema monocromo con cristal (liquid glass) compartido por las tarjetas, los botones y las estadísticas.

Radios como en Sonris: 40 px en tarjetas grandes, 28 px en medianas, 9999 px (píldora) en botones.
Un SVG servido como imagen no puede usar backdrop-filter: el vidrio se simula con un relleno
translúcido en degradado, un reflejo diagonal, un filo de luz arriba y una sombra suave.
"""

TEMAS = {
    # tinta = blanco en oscuro, negro en claro; todo lo demás es esa tinta con opacidad
    "dark": dict(ink="#ffffff", fill=(".09", ".03"), edge=".16", hi=".45", sheen=".10", shadow=".55"),
    "light": dict(ink="#000000", fill=(".035", ".012"), edge=".09", hi="1", sheen=".9", shadow=".10"),
}


def defs(t, uid):
    """Gradientes y sombra del vidrio; uid evita choques de id entre SVGs."""
    ink = t["ink"]
    luz = "#ffffff"
    return f'''<defs>
  <linearGradient id="f{uid}" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{ink}" stop-opacity="{t["fill"][0]}"/>
    <stop offset="1" stop-color="{ink}" stop-opacity="{t["fill"][1]}"/>
  </linearGradient>
  <linearGradient id="s{uid}" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{luz}" stop-opacity="{t["sheen"]}"/>
    <stop offset=".45" stop-color="{luz}" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="h{uid}" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{luz}" stop-opacity="{t["hi"]}"/>
    <stop offset=".35" stop-color="{luz}" stop-opacity="0"/>
  </linearGradient>
  <filter id="d{uid}" x="-10%" y="-10%" width="120%" height="140%">
    <feDropShadow dx="0" dy="6" stdDeviation="9" flood-color="#000000" flood-opacity="{t["shadow"]}"/>
  </filter>
</defs>'''


def vidrio(t, uid, x, y, w, h, r):
    """Capas del panel de vidrio: sombra + relleno, reflejo, filo de luz y borde."""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="url(#f{uid})" filter="url(#d{uid})"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="url(#s{uid})"/>'
            f'<rect x="{x + .5}" y="{y + .5}" width="{w - 1}" height="{h - 1}" rx="{r - .5}" fill="none" '
            f'stroke="url(#h{uid})" stroke-width="1"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" '
            f'stroke="{t["ink"]}" stroke-opacity="{t["edge"]}"/>')
