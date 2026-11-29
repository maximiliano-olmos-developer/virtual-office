# Genera README.md (ES) y README.en.md (EN) con el estilo visual de Island Crew. Uso: python3 scripts/gen_readme.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import readme_kit as K

LI = "https://www.linkedin.com/in/maximiliano-olmos-sanchez/"
ME = f"[Maximiliano Olmos Sánchez]({LI})"
U = "docs/assets/ui/"
NAVK = ["que", "funciones", "marcha", "arq", "tec", "lic"]
ANCH = ["a-que", "a-func", "a-marcha", "a-arq", "a-tec", "a-lic"]
STACK = [("Next.js", "15 · App Router", "000000", "nextdotjs"), ("React", "19", "61DAFB", "react"), ("three.js", "3D office", "873DFF", "threedotjs"),
         ("TypeScript", "5", "3178C6", "typescript"), ("Supabase", "auth · Postgres", "3ECF8E", "supabase"), ("GitHub Actions", "24/7 cycle", "2088FF", "githubactions"),
         ("Groq · Gemini · OpenRouter", "free LLMs", "FFB52E", None), ("Ollama", "local AI", "00D9FF", "ollama"), ("Kenney", "CC0 3D models", "FF6B47", None)]

L = {
"es": dict(file="README.md", nav=["QUÉ ES", "FUNCIONES", "PUESTA EN MARCHA", "ARQUITECTURA", "TECNOLOGÍA", "LICENCIA"],
 tag="Una empresa que se mejora sola: oficina 3D con 43 agentes de IA, estudio de marketing y vídeo, y un ciclo 24/7.",
 cap="Imagen promocional: las cifras y escenas son ilustrativas.",
 sec=[("QUÉ ES", "una oficina virtual en blanco, lista para tu proyecto"), ("QUÉ INCLUYE", "seis módulos, una sola oficina"), ("CÓMO TRABAJA", "de tu orden a una propuesta lista para aprobar"),
      ("PUESTA EN MARCHA", "de cero a la oficina en seis pasos"), ("ARQUITECTURA", "Next.js, Supabase y el ciclo 24/7"), ("TECNOLOGÍA", "con qué está construida"),
      ("PERSONALIZAR E INSTALAR", "un archivo para cambiarlo todo"), ("LICENCIA Y CRÉDITOS", "uso no comercial con aviso obligatorio")],
 stats=[("43", "AGENTES IA"), ("4", "ÁREAS"), ("24/7", "CICLO"), ("1", "ARCHIVO DE CONFIG")],
 ticker=["OFICINA 3D EN VIVO", "CIRO COORDINA", "43 AGENTES", "ESTUDIO YOUTUBE", "NADA SE PUBLICA SIN APROBACIÓN", "LLM GRATUITOS", "HECHO EN CANARIAS"],
 pipe=(["TU ORDEN", "CIRO", "JEFES", "ESPECIALISTAS", "CONTROL", "PROPUESTA"], ["chat · tarea", "coordinador", "3 áreas", "26 + 13 YouTube", "calidad", "tú apruebas"]),
 cards=[("office", "OFICINA 3D", "Vista isométrica, mapa y vista pública hechas con three.js."),
        ("brain", "43 AGENTES", "CIRO, 3 jefes de área, 26 especialistas y 13 del Estudio YouTube."),
        ("reel", "ESTUDIO DE MARKETING", "Carteles, anuncios, campañas, guiones y vídeo con control de calidad."),
        ("up", "ESTUDIO YOUTUBE", "Ideas, ganchos, guiones e informes para tu canal."),
        ("chart", "INTELLIGENCE", "Conectores, búsqueda web e informes diarios."),
        ("shield", "CONTROL HUMANO", "Todo son propuestas: nada se publica ni se gasta sin tu aprobación.")],
 what="**Oficina Virtual** es una oficina 3D con **43 agentes de IA** (CIRO + 3 jefes de área + 26 especialistas + 13 del Estudio YouTube), un **Estudio de Marketing y Vídeo** con todo el proceso de creación y un **ciclo 24/7**. Viene **en blanco**: no sabe para quién trabaja hasta que se lo dices en un solo archivo.",
 note="Los agentes son **perfiles con prompt** (rol, misión y palabras clave de enrutado), no modelos entrenados. Todo lo que producen son **propuestas**: nada se publica ni se gasta sin aprobación humana.",
 shot="La oficina 3D en funcionamiento: áreas, agentes y la cola de tareas en vivo.",
 steps=["`npm install`", "Copia `.env.example` a `.env.local` y rellena Supabase, `OWNER_EMAIL`, `CRON_SECRET` y al menos una clave de LLM.",
        "En Supabase → **SQL Editor**: pega y ejecuta `supabase/oficina.sql` y después `insert into public.oficina_admins (email) values ('tu-correo@ejemplo.com');`",
        "Crea tu usuario en Supabase Auth (el mismo correo que `OWNER_EMAIL`).", "Edita **`src/oficina.config.ts`**: nombre, sector, público, tono, web, ciudad y colores.", "`npm run dev` y abre `/oficina`."],
 arch="La oficina es una app Next.js (App Router). Los agentes se generan desde `src/oficina.config.ts`, guardan su estado en Supabase y llaman al primer proveedor de IA disponible. Un workflow de GitHub Actions despierta a la oficina cada 15 minutos.",
 mer=("Tú", "Oficina 3D<br>Next.js + three.js", "CIRO<br>enrutado por palabras clave", "Jefes y especialistas", "Proveedores de IA<br>Groq · Gemini · OpenRouter · Ollama", "Supabase<br>tareas · memoria · auth", "Ciclo 24/7<br>GitHub Actions", "Propuesta<br>tú apruebas"),
 cycle="En GitHub: variable `OFICINA_URL` (tu dominio) y secreto `CRON_SECRET` (el mismo que en el servidor). El workflow `.github/workflows/oficina-ciclo.yml` llama a `/api/oficina/ciclo` cada 15 minutos; si no hay `OFICINA_URL`, se omite sin dar error.",
 prov="Proveedores de IA gratuitos o de pago (Groq, Gemini, OpenRouter, OpenAI-compatible, Ollama y otros) y búsqueda web (Exa, Serper, Tavily). Con `LLM_PROVIDER=free` solo usa los gratuitos.",
 custom="`src/oficina.config.ts` define proyecto, CEO, zona horaria, idioma y marca visual. Los prompts de los 43 agentes se generan desde ahí. Los nombres están en `nombresPropios.ts` y las misiones en `agentes.ts` (ver [docs/AGENTES.md](docs/AGENTES.md)).",
 inst="Instalarla dentro de otro proyecto Next.js:", inst2="Copia el módulo sin sobrescribir (usa `--forzar` si quieres), añade `three` y `@supabase/supabase-js` y te indica los pasos. Requiere Next.js App Router con carpeta `src/`, alias `@/*` y `allowImportingTsExtensions`.",
 tests="Pruebas: `npm test` · Tipos: `npm run typecheck`",
 lic="Licencia **PolyForm Noncommercial 1.0.0**: puedes usarla, estudiarla y adaptarla para fines no comerciales; para uso comercial, escribe a **hola@islandcrew.es**. Consulta [LICENSE](LICENSE).",
 third="Los modelos 3D de mobiliario son de Kenney (CC0), ver `THIRD_PARTY/`. Las imágenes de las cabras de `public/oficina` y `public/models/cabra` son arte de la oficina original: sustitúyelas por las tuyas si la redistribuyes.",
 notice="Si usas o adaptas este proyecto, mantén este crédito y el aviso de la licencia.",
 credit=f"Creado por **{ME}** para Island Crew Marketing", made="Hecho en Canarias 🌴",
 h=["✨ Qué es", "🧩 Qué incluye", "⚡ Cómo trabaja", "🚀 Puesta en marcha", "🏗️ Arquitectura", "🛠️ Tecnología", "🎛️ Personalizar e instalar", "📜 Licencia y créditos"],
 cyc_h="🔁 Ciclo 24/7", prov_h="🤖 Proveedores de IA"),
"en": dict(file="README.en.md", nav=["WHAT IT IS", "FEATURES", "GET STARTED", "ARCHITECTURE", "TECH STACK", "LICENSE"],
 tag="A self-improving company: a 3D office with 43 AI agents, a marketing and video studio, and a 24/7 cycle.",
 cap="Promotional image: figures and scenes are illustrative.",
 sec=[("WHAT IT IS", "a blank virtual office, ready for your project"), ("WHAT'S INSIDE", "six modules, one office"), ("HOW IT WORKS", "from your request to a proposal ready to approve"),
      ("GET STARTED", "from zero to the office in six steps"), ("ARCHITECTURE", "Next.js, Supabase and the 24/7 cycle"), ("TECH STACK", "what it is built with"),
      ("CUSTOMISE & INSTALL", "one file to change everything"), ("LICENSE & CREDITS", "non-commercial use with required notice")],
 stats=[("43", "AI AGENTS"), ("4", "AREAS"), ("24/7", "CYCLE"), ("1", "CONFIG FILE")],
 ticker=["LIVE 3D OFFICE", "CIRO COORDINATES", "43 AGENTS", "YOUTUBE STUDIO", "NOTHING SHIPS WITHOUT APPROVAL", "FREE LLMS", "MADE IN THE CANARY ISLANDS"],
 pipe=(["YOUR ASK", "CIRO", "LEADS", "SPECIALISTS", "QA", "PROPOSAL"], ["chat · task", "coordinator", "3 areas", "26 + 13 YouTube", "quality check", "you approve"]),
 cards=[("office", "3D OFFICE", "Isometric view, map and public view built with three.js."),
        ("brain", "43 AGENTS", "CIRO, 3 area leads, 26 specialists and 13 in the YouTube Studio."),
        ("reel", "MARKETING STUDIO", "Posters, ads, campaigns, scripts and video with quality control."),
        ("up", "YOUTUBE STUDIO", "Ideas, hooks, scripts and reports for your channel."),
        ("chart", "INTELLIGENCE", "Connectors, web search and daily reports."),
        ("shield", "HUMAN CONTROL", "Everything is a proposal: nothing is published or spent without you.")],
 what="**Virtual Office** is a 3D office with **43 AI agents** (CIRO + 3 area leads + 26 specialists + 13 in the YouTube Studio), a **Marketing & Video Studio** covering the whole creative process, and a **24/7 cycle**. It ships **blank**: it doesn't know who it works for until you tell it in a single file.",
 note="Agents are **prompted profiles** (role, mission and routing keywords), not trained models. Everything they produce is a **proposal**: nothing is published or spent without human approval.",
 shot="The 3D office at work: areas, agents and the live task queue.",
 steps=["`npm install`", "Copy `.env.example` to `.env.local` and fill in Supabase, `OWNER_EMAIL`, `CRON_SECRET` and at least one LLM key.",
        "In Supabase → **SQL Editor**: run `supabase/oficina.sql`, then `insert into public.oficina_admins (email) values ('you@example.com');`",
        "Create your user in Supabase Auth (same email as `OWNER_EMAIL`).", "Edit **`src/oficina.config.ts`**: name, sector, audience, tone, website, city and colours.", "`npm run dev` and open `/oficina`."],
 arch="The office is a Next.js (App Router) app. Agents are generated from `src/oficina.config.ts`, keep their state in Supabase and call the first available AI provider. A GitHub Actions workflow wakes the office every 15 minutes.",
 mer=("You", "3D office<br>Next.js + three.js", "CIRO<br>keyword routing", "Leads and specialists", "AI providers<br>Groq · Gemini · OpenRouter · Ollama", "Supabase<br>tasks · memory · auth", "24/7 cycle<br>GitHub Actions", "Proposal<br>you approve"),
 cycle="On GitHub: repository variable `OFICINA_URL` (your domain) and secret `CRON_SECRET` (same as on the server). The workflow `.github/workflows/oficina-ciclo.yml` calls `/api/oficina/ciclo` every 15 minutes; without `OFICINA_URL` it is skipped, not failed.",
 prov="Free or paid AI providers (Groq, Gemini, OpenRouter, OpenAI-compatible, Ollama and others) and web search (Exa, Serper, Tavily). With `LLM_PROVIDER=free` it only uses free ones.",
 custom="`src/oficina.config.ts` defines project, CEO, time zone, language and visual brand. All 43 agent prompts are generated from it. Names live in `nombresPropios.ts` and missions in `agentes.ts` (see [docs/AGENTES.md](docs/AGENTES.md)).",
 inst="Install it inside another Next.js project:", inst2="Copies the module without overwriting (use `--forzar` to force), adds `three` and `@supabase/supabase-js` and prints the next steps. Requires Next.js App Router with a `src/` folder, the `@/*` alias and `allowImportingTsExtensions`.",
 tests="Tests: `npm test` · Types: `npm run typecheck`",
 lic="Licensed under **PolyForm Noncommercial 1.0.0**: use, study and adapt it for non-commercial purposes; for commercial use, write to **hola@islandcrew.es**. See [LICENSE](LICENSE).",
 third="Furniture 3D models are by Kenney (CC0), see `THIRD_PARTY/`. The goat images in `public/oficina` and `public/models/cabra` are artwork from the original office: replace them with your own if you redistribute.",
 notice="If you use or adapt this project, please keep this credit and the license notice.",
 credit=f"Created by **{ME}** for Island Crew Marketing", made="Made in the Canary Islands 🌴",
 h=["✨ What it is", "🧩 What's inside", "⚡ How it works", "🚀 Get started", "🏗️ Architecture", "🛠️ Tech stack", "🎛️ Customise & install", "📜 License & credits"],
 cyc_h="🔁 24/7 cycle", prov_h="🤖 AI providers"),
}
from readme_langs_extra import EXTRA
L.update(EXTRA)


def svgs():
    K.OUT = "docs/assets/ui"; K.pulse()
    for k, x in L.items():
        for n, lab, col in zip(NAVK, x["nav"], [K.CY, K.VI, K.SU, K.CY, K.VI, K.CO]):
            K.nav(f"{k}-{n}", lab, col)
        for i, (a, b) in enumerate(x["sec"]):
            K.section(f"section-{k}-{i+1}.svg", f"{i+1:02d}", a, b)
        K.stats(f"stats-{k}.svg", [(a, b, c) for (a, b), c in zip(x["stats"], [K.CY, K.VI, K.SU, K.CO])])
        K.ticker(f"ticker-{k}.svg", x["ticker"])
        K.pipeline(f"pipeline-{k}.svg", *x["pipe"])
        for i, (ic, ti, tx) in enumerate(x["cards"]):
            K.card(f"feature-{k}-{i+1}.svg", ic, ti, K.wrap(tx), [K.CY, K.VI, K.SU, K.CO, K.CY, K.VI][i])


def det(s, b):
    return f"<details>\n<summary><b>{s}</b></summary>\n\n{b}\n\n</details>\n\n"


def build(k):
    x = L[k]; o = []; a = o.append

    def H(i, anchor=None):
        if anchor: a(f'\n<a id="{anchor}"></a>\n')
        a(f'\n<img src="{U}section-{k}-{i}.svg" alt="{x["sec"][i-1][0]}" width="100%">\n\n## {x["h"][i-1]}\n\n')

    a('<div align="center">\n\n<p>🌐 ' + " ".join(f'<a href="{f}"><img src="https://img.shields.io/badge/{n}-{"00D9FF" if c == k else "161B22"}?style=flat-square&labelColor=07132D" alt="{n}"></a>' for c, n, f in [("es", "Espa%C3%B1ol", "README.md"), ("en", "English", "README.en.md")]) + "</p>\n\n")
    a('<img src="docs/assets/banner-oficina.jpg" alt="Island Crew Virtual Office" width="100%">\n\n')
    a(f"<sub>{x['cap']}</sub>\n\n")
    a(" ".join(f'<a href="#{an}"><img src="{U}nav-{k}-{n}.svg" alt="{lab}" height="44"></a>' for n, an, lab in zip(NAVK, ANCH, x["nav"])) + "\n\n")
    a(f"<h3>{x['tag']}</h3>\n\n")
    a(f'<img src="{K.badge("Next.js", "15", "000000", "nextdotjs")}" alt="Next.js"> <img src="{K.badge("three.js", "3D", "873DFF", "threedotjs")}" alt="three.js"> <img src="{K.badge("Supabase", "Postgres", "3ECF8E", "supabase")}" alt="Supabase"> <img src="{K.badge("Agents", "43", "FFB52E")}" alt="43">\n\n')
    a(f'<img src="{U}ticker-{k}.svg" alt="status" width="100%">\n<img src="{U}pulse.svg" alt="" width="100%">\n\n</div>\n')
    H(1, "a-que"); a(x["what"] + f"\n\n> {x['note']}\n\n" + f'<img src="{U}stats-{k}.svg" alt="stats" width="100%">\n\n<div align="center"><img src="docs/assets/oficina-3d.png" alt="3D" width="100%"><br><sub>{x["shot"]}</sub></div>\n')
    H(2, "a-func"); a("<table>\n" + "".join(f'<tr><td width="50%"><img src="{U}feature-{k}-{r+1}.svg" width="100%"></td><td width="50%"><img src="{U}feature-{k}-{r+2}.svg" width="100%"></td></tr>\n' for r in (0, 2, 4)) + "</table>\n")
    H(3); a(f'<img src="{U}pipeline-{k}.svg" alt="pipeline" width="100%">\n')
    H(4, "a-marcha"); a("\n".join(f"{i+1}. {s}" for i, s in enumerate(x["steps"])) + "\n\n" + x["tests"] + "\n")
    m = x["mer"]
    H(5, "a-arq"); a(x["arch"] + f'\n\n```mermaid\nflowchart LR\n  U(["👤 {m[0]}"]) --> O["🏢 {m[1]}"]\n  O --> C["🐐 {m[2]}"]\n  C --> E["🧑‍💼 {m[3]}"]\n  E --> P["🤖 {m[4]}"]\n  E <--> S[("🗄️ {m[5]}")]\n  G["⏱️ {m[6]}"] --> C\n  E --> R{{"✅ {m[7]}"}}\n  R --> U\n```\n\n')
    a(det(x["cyc_h"], x["cycle"]) + det(x["prov_h"], x["prov"]))
    H(6, "a-tec"); a('<p align="center">\n' + "\n".join(f'<img src="{K.badge(n, mm, c, l)}" alt="{n}">' for n, mm, c, l in STACK) + "\n</p>\n")
    H(7); a(x["custom"] + f"\n\n{x['inst']}\n\n```bash\nnode scripts/instalar.mjs /ruta/a/tu-proyecto\n```\n\n{x['inst2']}\n")
    H(8, "a-lic"); a(f"{x['lic']}\n\n<sub>{x['third']}</sub>\n\n<sub>{x['notice']} Required Notice: Copyright (c) 2026 Maximiliano Olmos Sánchez ({LI})</sub>\n")
    a(f'\n<img src="{U}pulse.svg" alt="" width="100%">\n\n<div align="center">\n\n<img src="public/oficina/cabra-direccion.png" width="140" alt="Island Crew">\n\n{x["credit"]}<br>\n**hola@islandcrew.es** · <b>{x["made"]}</b>\n\n</div>\n')
    return "".join(o)


if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    svgs()
    for k, x in L.items():
        open(x["file"], "w", encoding="utf-8").write(build(k)); print("escrito", x["file"])
