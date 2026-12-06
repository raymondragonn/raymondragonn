"""Genera las piezas estáticas del perfil en inglés y español, tema claro y oscuro:
encabezado, tarjetas de proyectos y botones de contacto (assets/<lang>/...).

Edita los textos y corre: python3 scripts/cards.py
"""
from pathlib import Path
from textwrap import wrap
from xml.sax.saxutils import escape

from tema import TEMAS, defs, vidrio

ASSETS = Path(__file__).resolve().parent.parent / "assets"
FUENTE = '-apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif'
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

TXT = {
    "en": {
        "roles": ["web and mobile products, end to end", "building Selo, digital loyalty cards",
                  "founder of Kodeo, a software studio"],
        "cat": {"Work": "Work", "Personal": "Personal", "Academic": "Academic"},
        "links": {"portfolio": "Portfolio", "linkedin": "LinkedIn", "email": "Email", "resume": "Resume"},
        "desc": {
            "selo": "Digital loyalty cards for local businesses, with wallet passes, push and a web panel",
            "kodeo": "Website and client portal of my software studio, with Stripe payments",
            "programar-redes-meta": "Open-source Agent Skill to schedule Facebook and Instagram posts via the Graph API",
            "sharebill": "Bill-splitting app that scans receipts with AI and settles debts",
            "sonris": "Bilingual dental clinic website in Madrid with a client edit mode",
            "tudi": "E-learning platform that teaches a seven-phase design method, with paid enrollment",
        },
    },
    "es": {
        "roles": ["productos web y móviles, de punta a punta", "construyendo Selo, tarjetas de lealtad",
                  "fundador de Kodeo, estudio de software"],
        "cat": {"Work": "Laboral", "Personal": "Personal", "Academic": "Académico"},
        "links": {"portfolio": "Portafolio", "linkedin": "LinkedIn", "email": "Correo", "resume": "CV"},
        "desc": {
            "selo": "Tarjetas de lealtad digitales para negocios locales, con wallet, avisos y panel web",
            "kodeo": "Sitio y portal de clientes de mi estudio de software, con pagos por Stripe",
            "programar-redes-meta": "Skill de código abierto para programar posts en Facebook e Instagram",
            "sharebill": "App para dividir cuentas que lee tickets con IA y salda deudas",
            "sonris": "Sitio bilingüe de una clínica dental en Madrid con modo edición para el cliente",
            "tudi": "Plataforma de cursos que enseña un método de diseño en siete fases, con pago",
        },
    },
}

PROYECTOS = [  # slug, título, categoría, stack
    ("selo", "Selo", "Work", "Laravel · Angular · Capacitor · PostgreSQL"),
    ("kodeo", "Kodeo", "Work", "Astro · React · PHP · Stripe"),
    ("programar-redes-meta", "programar-redes-meta", "Personal", "Python · Meta Graph API · Claude Code"),
    ("sharebill", "ShareBill", "Personal", "React Native · Expo · FastAPI · Gemini"),
    ("sonris", "Sonris", "Work", "Astro · React · PHP · Docker"),
    ("tudi", "Tudi", "Work", "Angular · TypeScript · Stripe"),
]

ICONOS = {  # trazos de 24×24, en la tinta del tema
    "portfolio": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
    "linkedin": '<rect x="3" y="3" width="18" height="18" rx="4"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/>',
    "email": '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M4 7l8 6 8-6"/>',
    "resume": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>',
}


def svg(w, h, label, cuerpo, t, uid, css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(label)}">\n<style>text {{ font-family: {FUENTE}; }} {css}</style>\n'
            f'{defs(t, uid)}\n{cuerpo}\n</svg>\n')


def tarjeta(titulo, cat, desc, stack, t, uid):
    ink = t["ink"]
    lineas = "".join(f'<text x="34" y="{88 + 20 * i}" fill="{ink}" fill-opacity=".62" font-size="13.5">{escape(l)}</text>'
                     for i, l in enumerate(wrap(desc, 50)[:2]))
    ancho = 16 + 7.2 * len(cat)
    css = (".a { animation: nudge 2.6s ease-in-out infinite; } "
           "@keyframes nudge { 0%, 70%, 100% { transform: none; } 80% { transform: translate(2px, -2px); } } "
           "@media (prefers-reduced-motion: reduce) { .a { animation: none; } }")
    cuerpo = (vidrio(t, uid, 10, 8, 400, 160, 28) +
              f'<text x="34" y="54" fill="{ink}" font-size="18" font-weight="650">{escape(titulo)}</text>'
              f'<g class="a" fill="none" stroke="{ink}" stroke-opacity=".7" stroke-width="1.6" stroke-linecap="round">'
              f'<path d="M370 40 L382 28 M374 28 H382 V36"/></g>{lineas}'
              f'<rect x="34" y="122" width="{ancho:.0f}" height="22" rx="11" fill="none" stroke="{ink}" stroke-opacity=".35"/>'
              f'<text x="{34 + ancho / 2:.0f}" y="137" fill="{ink}" font-size="11.5" font-weight="600" text-anchor="middle">{cat}</text>'
              f'<text x="386" y="137" fill="{ink}" fill-opacity=".55" font-size="11.5" font-family="{MONO}" '
              f'text-anchor="end">{escape(stack)}</text>')
    return svg(420, 182, titulo, cuerpo, t, uid, css)


def boton(clave, texto, t, uid):
    ink = t["ink"]
    w = int(62 + 7.6 * len(texto))
    cuerpo = (vidrio(t, uid, 6, 4, w, 40, 20) +
              f'<g transform="translate(22 14) scale(.83)" fill="none" stroke="{ink}" stroke-width="1.8" '
              f'stroke-linecap="round" stroke-linejoin="round">{ICONOS[clave]}</g>'
              f'<text x="50" y="29" fill="{ink}" font-size="14" font-weight="600">{escape(texto)}</text>')
    return svg(w + 12, 54, texto, cuerpo, t, uid)


def encabezado(roles, t, uid):
    ink = t["ink"]
    css = f'''
  .tag  {{ opacity: 0; animation: in .8s ease-out .1s forwards; }}
  .name {{ opacity: 0; animation: up .9s cubic-bezier(.2,.7,.2,1) .3s forwards; }}
  .line {{ stroke-dasharray: 760; stroke-dashoffset: 760; animation: draw 1.4s ease-in-out .7s forwards; }}
  .role {{ opacity: 0; }}
  .r1 {{ animation: cycle 12s ease-in-out 1.2s infinite; }}
  .r2 {{ animation: cycle 12s ease-in-out 5.2s infinite; }}
  .r3 {{ animation: cycle 12s ease-in-out 9.2s infinite; }}
  .caret {{ animation: blink 1.1s steps(1) infinite; }}
  @keyframes in    {{ to {{ opacity: 1; }} }}
  @keyframes up    {{ from {{ opacity: 0; transform: translateY(10px); }} to {{ opacity: 1; transform: none; }} }}
  @keyframes draw  {{ to {{ stroke-dashoffset: 0; }} }}
  @keyframes cycle {{ 0% {{ opacity: 0; }} 4%, 30% {{ opacity: 1; }} 34%, 100% {{ opacity: 0; }} }}
  @keyframes blink {{ 50% {{ opacity: 0; }} }}
  @media (prefers-reduced-motion: reduce) {{
    .tag, .name {{ animation: none; opacity: 1; }} .line {{ animation: none; stroke-dashoffset: 0; }}
    .role, .caret {{ animation: none; }} .r1 {{ opacity: 1; }}
  }}'''
    roles_svg = "".join(f'<text class="role r{i + 1}" x="62" y="170" fill="{ink}" fill-opacity=".62" '
                        f'font-size="17" font-family="{MONO}">{escape(r)}</text>' for i, r in enumerate(roles))
    cuerpo = (f'<text class="tag" x="40" y="50" fill="{ink}" fill-opacity=".5" font-size="15" font-family="{MONO}">~/raymondragonn</text>'
              f'<text class="name" x="38" y="112" fill="{ink}" font-size="52" font-weight="650" letter-spacing="-1.5">Ray Mondragón.</text>'
              f'<line class="line" x1="40" y1="136" x2="800" y2="136" stroke="{ink}" stroke-opacity=".2"/>'
              f'<text class="caret" x="40" y="170" fill="{ink}" font-size="17" font-family="{MONO}">&gt;</text>{roles_svg}')
    return svg(840, 200, "Ray Mondragón", cuerpo, t, uid, css)


if __name__ == "__main__":
    n = 0
    for lang, x in TXT.items():
        for tema, t in TEMAS.items():
            d = ASSETS / lang
            (d / "cards").mkdir(parents=True, exist_ok=True)
            (d / f"header-{tema}.svg").write_text(encabezado(x["roles"], t, "h"))
            for slug, titulo, cat, stack in PROYECTOS:
                (d / "cards" / f"{slug}-{tema}.svg").write_text(
                    tarjeta(titulo, x["cat"][cat], x["desc"][slug], stack, t, "c"))
            for clave, texto in x["links"].items():
                (d / f"link-{clave}-{tema}.svg").write_text(boton(clave, texto, t, "b"))
            n += 1 + len(PROYECTOS) + len(x["links"])
    print(f"{n} SVG en {ASSETS}")
