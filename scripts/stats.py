"""Genera assets/stats-{dark,light}.svg con datos de la API de GitHub. Solo biblioteca estándar.

Uso: GITHUB_TOKEN=... python3 scripts/stats.py [usuario]
"""
import json, os, sys, urllib.request
from datetime import date
from pathlib import Path

from tema import TEMAS, defs, vidrio

USER = sys.argv[1] if len(sys.argv) > 1 else "raymondragonn"
OUT = Path(__file__).resolve().parent.parent / "assets"

Q = """query($u:String!){user(login:$u){
  createdAt
  contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}
  repositories(ownerAffiliations:OWNER,isFork:false,first:100){totalCount nodes{
    stargazerCount languages(first:10,orderBy:{field:SIZE,direction:DESC}){edges{size node{name color}}}}}
}}"""


def consultar():
    req = urllib.request.Request("https://api.github.com/graphql",
                                 data=json.dumps({"query": Q, "variables": {"u": USER}}).encode(),
                                 headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}",
                                          "User-Agent": "profile-stats"})
    r = json.load(urllib.request.urlopen(req, timeout=60))
    if "errors" in r:
        sys.exit(r["errors"])
    return r["data"]["user"]


def actividad(dias):
    """(días con al menos una contribución, máximo de contribuciones en un día)."""
    return sum(1 for d in dias if d["contributionCount"]), max((d["contributionCount"] for d in dias), default=0)


def calcular(u):
    cal = u["contributionsCollection"]["contributionCalendar"]
    dias = [d for w in cal["weeks"] for d in w["contributionDays"]]
    activos, mejor = actividad(dias)
    langs = {}
    for repo in u["repositories"]["nodes"]:
        for e in repo["languages"]["edges"]:
            n = e["node"]["name"]
            tam, color = langs.get(n, (0, e["node"]["color"]))
            langs[n] = (tam + e["size"], color or "#8b949e")
    total = sum(t for t, _ in langs.values()) or 1
    top = sorted(langs.items(), key=lambda x: -x[1][0])[:6]
    return {
        "contribuciones": cal["totalContributions"],
        "repos": u["repositories"]["totalCount"],
        "estrellas": sum(r["stargazerCount"] for r in u["repositories"]["nodes"]),
        "activos": activos, "mejor": mejor,
        "langs": [(n, c, t / total) for n, (t, c) in top],
    }


ETIQ = {
    "en": dict(act="Activity", langs="Most used languages", contrib="Contributions, last year",
               dias="Active days, last year", mejor="Busiest day", contribs="contributions",
               repos="Repositories", upd="Updated"),
    "es": dict(act="Actividad", langs="Lenguajes más usados", contrib="Contribuciones, último año",
               dias="Días activos, último año", mejor="Día con más actividad", contribs="contribuciones",
               repos="Repositorios", upd="Actualizado"),
}


def svg(s, t, e):
    ink = t["ink"]
    filas = [(e["contrib"], s["contribuciones"]), (e["dias"], s["activos"]),
             (e["mejor"], f"{s['mejor']} {e['contribs']}"), (e["repos"], s["repos"])]
    izq = "".join(
        f'<g class="f" style="animation-delay:{.15 * i:.2f}s"><text x="46" y="{84 + 34 * i}" class="k">{k}</text>'
        f'<text x="384" y="{84 + 34 * i}" class="v" text-anchor="end">{v}</text></g>'
        for i, (k, v) in enumerate(filas))
    der = ""
    for i, (n, _c, p) in enumerate(s["langs"]):
        y = 80 + 24 * i
        der += (f'<text x="446" y="{y}" class="k">{n}</text>'
                f'<text x="800" y="{y}" class="k" text-anchor="end">{p * 100:.1f}%</text>'
                f'<rect x="540" y="{y - 9}" width="200" height="8" rx="4" fill="{ink}" fill-opacity=".1"/>'
                f'<rect class="b" style="animation-delay:{.3 + .1 * i:.2f}s" x="540" y="{y - 9}" '
                f'width="{max(4, min(200, round(200 * p)))}" height="8" rx="4" fill="{ink}" fill-opacity="{.9 - .12 * i:.2f}"/>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="860" height="262" viewBox="0 0 860 262" role="img" aria-label="GitHub stats">
<style>
  text {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
  .t {{ fill: {ink}; font-size: 15px; font-weight: 650; }}
  .k {{ fill: {ink}; fill-opacity: .6; font-size: 13px; }}
  .v {{ fill: {ink}; font-size: 18px; font-weight: 650; }}
  .f {{ opacity: 0; animation: in .6s ease-out forwards; }}
  .b {{ transform-box: fill-box; transform-origin: left; transform: scaleX(0); animation: grow 1s cubic-bezier(.2,.7,.2,1) forwards; }}
  @keyframes in {{ to {{ opacity: 1; }} }}
  @keyframes grow {{ to {{ transform: scaleX(1); }} }}
  @media (prefers-reduced-motion: reduce) {{ .f {{ animation: none; opacity: 1; }} .b {{ animation: none; transform: none; }} }}
</style>
{defs(t, "st")}
{vidrio(t, "st", 10, 8, 840, 236, 40)}
<text x="46" y="50" class="t">{e["act"]}</text><text x="446" y="50" class="t">{e["langs"]}</text>
<line x1="416" y1="36" x2="416" y2="216" stroke="{ink}" stroke-opacity=".12"/>
{izq}{der}
<text x="46" y="224" class="k">{e["upd"]} {date.today().isoformat()}</text>
</svg>
'''


if __name__ == "__main__":
    s = calcular(consultar())
    for lang, e in ETIQ.items():
        (OUT / lang).mkdir(parents=True, exist_ok=True)
        for nombre, t in TEMAS.items():
            (OUT / lang / f"stats-{nombre}.svg").write_text(svg(s, t, e))
    print(json.dumps({k: v for k, v in s.items() if k != "langs"}))
