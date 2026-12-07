"""Genera README.md (inglés) y README.es.md (español).

La lista de proyectos sale de las descripciones de los repos públicos («Categoría · resumen»).
Uso: python3 scripts/readme.py   (necesita gh con sesión iniciada)
"""
import json, subprocess
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
U = "raymondragonn"

DESTACADOS = [  # slug de la tarjeta, enlace
    ("selo", "https://selo.com.mx"), ("kodeo", "https://kodeo.mx"),
    ("programar-redes-meta", f"https://github.com/{U}/programar-redes-meta"),
    ("sharebill", "https://devpost.com/software/sharebill"), ("sonris", "https://sonris.es"),
    ("tudi", "https://www.holatudi.com"),
]
LINKS = [("portfolio", "https://raymondraagon.com"), ("linkedin", f"https://www.linkedin.com/in/{U}/"),
         ("email", "mailto:raymondraagon@gmail.com"),
         ("resume", "https://drive.google.com/drive/folders/1uYKUOCRvvPdqvrrAerPiTqpf3Geabo7o?usp=sharing")]
STACK = ["angular", "react", "astro", "typescript", "tailwindcss", "laravel", "php", "python", "fastapi",
         "postgresql", "mysql", "docker", "githubactions", "linux"]

TXT = {
    "en": dict(archivo="README.md", selector='<b>English</b> · <a href="README.es.md">Español</a>',
               intro="I build web and mobile products end to end: database, API, apps and the store listing. "
                     "I run [Kodeo](https://kodeo.mx), a small software studio, and I'm building "
                     "[Selo](https://selo.com.mx).",
               dest="Featured", stack="Stack", act="Activity", todos="All projects", repos="repositories",
               cat={"Work": "Work", "Personal": "Personal", "Academic": "Academic"},
               snake="Contribution graph with a snake eating the contributions"),
    "es": dict(archivo="README.es.md", selector='<a href="README.md">English</a> · <b>Español</b>',
               intro="Construyo productos web y móviles de punta a punta: base de datos, API, apps y su "
                     "publicación en tiendas. Dirijo [Kodeo](https://kodeo.mx), un pequeño estudio de software, "
                     "y estoy construyendo [Selo](https://selo.com.mx).",
               dest="Destacados", stack="Stack", act="Actividad", todos="Todos los proyectos",
               repos="repositorios", cat={"Work": "Laboral", "Personal": "Personal", "Academic": "Académico"},
               snake="Gráfica de contribuciones con una serpiente que se las come"),
}

ES = {  # descripción en español de cada repo público
    "simple_notes_room-app-mobile-full": "App Android de notas con almacenamiento local en Room, en Kotlin",
    "cangrejo_azul-site-web-back": "Back end en FastAPI de la plataforma de ciencia ciudadana para el cangrejo azul",
    "flecha_amarilla-app-web-back": "API en Spring Boot que emite, timbra y envía facturas CFDI 4.0 para Flecha Amarilla",
    "hackathon_cfdi-app-web-back": "API de hackathon en Spring Boot con autenticación JWT y timbrado de facturas CFDI",
    "nasa_spaceapps-site-web-full": "Base en Django de un proyecto de equipo para el NASA Space Apps Challenge",
    "azure_facturacion-app-web-back": "API de facturación reactiva en Spring Boot sobre Azure Cosmos DB con timbrado CFDI",
    "chat_websockets-app-web-full": "Chat grupal en tiempo real con WebSockets, STOMP y SockJS en Spring Boot",
    "tudi-app-web-back": "Back end en FastAPI de la plataforma de cursos Tudi, con pagos por Stripe",
    "aixa-landingpage-web-back": "API REST en PHP y MySQL para el catálogo de servicios y el contacto de Cosmetología Aixa",
    "aixa_node-landingpage-web-back": "API en Express y MongoDB con autenticación JWT para el sitio de Cosmetología Aixa",
    "aranza-landingpage-web-front": "Landing para una coach de fitness para mujeres, con reservas en Calendly, en Angular",
    "memorial-site-web-back": "API en PHP y MySQL para los mensajes de condolencia de Memorial Veracruz",
    "ferandsean-site-web-back": "API en PHP y MySQL para confirmar asistencia a la boda de Fer y Sean",
    "myservices-landingpage-web-back": "Endpoint en PHP que envía por correo los contactos de la landing de servicios",
    "calculadora-app-web-front": "Calculadora básica como PWA en HTML, CSS y JavaScript",
    "cangrejo_azul-site-web-front": "Plataforma en Angular para la conservación del cangrejo azul en Alvarado, Veracruz",
    "conquerandwin-game-desktop-full": "Juego 2D de exploración pirata con inventario en lista enlazada, en OpenGL y Freeglut",
    "fac2go-app-web-back": "API de facturación reactiva con Spring Boot, Azure Cosmos DB y timbrado CFDI de SW Sapien",
    "fac2go-app-web-front": "Portal de facturación electrónica CFDI 4.0 para clientes y administradores, en Angular",
    "grcardenas-site-web-front": "Sitio corporativo de GR Cárdenas Construcciones en Astro y PHP",
    "gas_emissions_v2-site-web-full": "Sitio en Django con mapas de emisiones de seis países, API REST y respuestas de Gemini",
    "gas_emissions-site-web-full": "Prototipo en Django que mapea emisiones de CO2 y metano por estado de EE. UU.",
    "inventario_tienda-app-console-full": "Inventario de tienda en consola con Java, patrón DAO, JDBC y MySQL",
    "kodeo-site-web-front": "Sitio y portal de clientes de la agencia Kodeo con Astro, React, PHP y Stripe",
    "kodeotask-app-web-front": "Cliente en Angular de un gestor de tareas colaborativo",
    "kodeotask-app-web-back": "Servidor de tareas en Java con TCP/UDP, API REST, notificaciones y MySQL",
    "listado_personas-app-web-front": "Práctica CRUD en Angular de una lista de personas con Firebase",
    "myservices-landingpage-web-front": "Landing de servicios web freelance con formulario de contacto, en Angular",
    "panel_admin-app-web-front": "Panel en Angular para crear, editar y borrar servicios o productos",
    "simple_notes-app-mobile-front": "Base de una app de notas para Android en Kotlin con Jetpack Compose",
    "streaming_catalog-app-console-full": "Catálogo de streaming en consola con C: ordenamiento, búsqueda y programación dinámica",
    "sonris-site-web-front": "Sitio bilingüe con modo edición para la clínica dental Sonris en Madrid",
    "stratpharma-catalog-web-front": "Sitio de productos para el cuidado de heridas de Stratpharma Iberia, en React",
    "sharebill-app-mobile-full": "App para dividir cuentas con lectura de tickets por IA, en React Native y FastAPI",
    "waypoint-app-mobile-full": "App Android para guardar puntos geolocalizados con fotos, audio y etiquetas en un mapa",
    "aixa-landingpage-web-front": "Landing y administración de servicios para Cosmetología Aixa, en Angular",
    "memorial-site-web-front": "Propuesta de página memorial en línea para la funeraria Memorial Veracruz, en Angular",
    "ferandsean-site-web-front": "Sitio bilingüe de boda con confirmación de asistencia para Fer y Sean, en React",
    "programar-redes-meta": "Skill para agentes que programa posts en Facebook e Instagram con la Graph API de Meta",
}


def pic(base, alt, extra=""):
    return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="{base}-dark.svg">'
            f'<img alt="{alt}" src="{base}-light.svg"{extra}></picture>')


def icono(slug):
    a = f"https://cdn.simpleicons.org/{slug}"
    return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="{a}/ffffff">'
            f'<img alt="{slug}" src="{a}/000000" width="30" height="30"></picture>')


def proyectos(lang, x):
    repos = json.loads(subprocess.check_output(
        ["gh", "repo", "list", U, "--limit", "200", "--visibility", "public", "--json", "name,description"]))
    grupos = {"Work": [], "Personal": [], "Academic": []}
    for r in sorted(repos, key=lambda r: r["name"].lower()):
        d = r["description"] or ""
        if " · " not in d:
            continue
        cat, resto = d.split(" · ", 1)
        if cat in grupos:
            resto = ES.get(r["name"], resto) if lang == "es" else resto
            grupos[cat].append(f'- [{r["name"]}](https://github.com/{U}/{r["name"]}): {resto}')
    return "\n".join(f"<details>\n<summary><b>{x['cat'][c]}</b> · {len(l)} {x['repos']}</summary>\n\n"
                     + "\n".join(l) + "\n\n</details>" for c, l in grupos.items())


def readme(lang, x):
    a = f"assets/{lang}"
    links = "\n".join(f'  <a href="{h.replace("{LANG}", lang.upper())}">{pic(f"{a}/link-{k}", k, " height=\"46\"")}</a>'
                      for k, h in LINKS if h)
    filas = ""
    for i in range(0, len(DESTACADOS), 2):
        filas += "<tr>" + "".join(f'<td><a href="{h}">{pic(f"{a}/cards/{s}", s, " width=\"400\"")}</a></td>'
                                  for s, h in DESTACADOS[i:i + 2]) + "</tr>\n"
    stack = "\n".join(f"  {icono(s)}&nbsp;" for s in STACK)
    return f'''<p align="right">{x["selector"]}</p>

{pic(f"{a}/header", "Ray Mondragón", ' width="100%"')}

{x["intro"]}

<p>
{links}
</p>

### {x["dest"]}

<table>
{filas}</table>

### {x["stack"]}

<p>
{stack}
</p>

### {x["act"]}

{pic(f"{a}/stats", x["act"], ' width="100%"')}

{pic("assets/snake", x["snake"], ' width="100%"')}

### {x["todos"]}

{proyectos(lang, x)}
'''


if __name__ == "__main__":
    for lang, x in TXT.items():
        (RAIZ / x["archivo"]).write_text(readme(lang, x))
        print(x["archivo"])
