<div align="center">

<p><a href="README.en.md"><img src="https://img.shields.io/badge/%F0%9F%87%AC%F0%9F%87%A7%20English-00D9FF?style=for-the-badge&labelColor=07132D" alt="English"></a> <a href="README.md"><img src="https://img.shields.io/badge/%F0%9F%87%AA%F0%9F%87%B8%20Espa%C3%B1ol-161B22?style=for-the-badge&labelColor=07132D" alt="Español"></a> <a href="README.de.md"><img src="https://img.shields.io/badge/%F0%9F%87%A9%F0%9F%87%AA%20Deutsch-161B22?style=for-the-badge&labelColor=07132D" alt="Deutsch"></a> <a href="README.pt.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B9%20Portugu%C3%AAs-161B22?style=for-the-badge&labelColor=07132D" alt="Português"></a> <a href="README.zh.md"><img src="https://img.shields.io/badge/%F0%9F%87%A8%F0%9F%87%B3%20%E4%B8%AD%E6%96%87-161B22?style=for-the-badge&labelColor=07132D" alt="中文"></a> <a href="README.pl.md"><img src="https://img.shields.io/badge/%F0%9F%87%B5%F0%9F%87%B1%20Polski-161B22?style=for-the-badge&labelColor=07132D" alt="Polski"></a> <a href="README.ru.md"><img src="https://img.shields.io/badge/%F0%9F%87%B7%F0%9F%87%BA%20%D0%A0%D1%83%D1%81%D1%81%D0%BA%D0%B8%D0%B9-161B22?style=for-the-badge&labelColor=07132D" alt="Русский"></a></p>

<img src="docs/assets/ui/hero-en.svg" alt="VIRTUAL OFFICE" width="100%">
<!-- contador:inicio -->
<p align="center"><img src="https://komarev.com/ghpvc/?username=MAXIMILIANOGROSS-virtual-office&label=%F0%9F%91%81%20VIEWS&color=00d4ff&style=for-the-badge" alt="VIEWS"></p>
<!-- contador:fin -->

<a href="#a-que"><img src="docs/assets/ui/nav-en-que.svg" alt="WHAT IT IS" height="44"></a> <a href="#a-func"><img src="docs/assets/ui/nav-en-funciones.svg" alt="FEATURES" height="44"></a> <a href="#a-marcha"><img src="docs/assets/ui/nav-en-marcha.svg" alt="GET STARTED" height="44"></a> <a href="#a-arq"><img src="docs/assets/ui/nav-en-arq.svg" alt="ARCHITECTURE" height="44"></a> <a href="#a-tec"><img src="docs/assets/ui/nav-en-tec.svg" alt="TECH STACK" height="44"></a> <a href="#a-lic"><img src="docs/assets/ui/nav-en-lic.svg" alt="LICENSE" height="44"></a>

<h3>A self-improving company: a 3D office with 43 AI agents, a marketing and video studio, and a 24/7 cycle.</h3>

<img src="https://img.shields.io/badge/Next.js-15-000000?style=for-the-badge&labelColor=07132D&logo=nextdotjs&logoColor=white" alt="Next.js"> <img src="https://img.shields.io/badge/three.js-3D-873DFF?style=for-the-badge&labelColor=07132D&logo=threedotjs&logoColor=white" alt="three.js"> <img src="https://img.shields.io/badge/Supabase-Postgres-3ECF8E?style=for-the-badge&labelColor=07132D&logo=supabase&logoColor=white" alt="Supabase"> <img src="https://img.shields.io/badge/Agents-43-FFB52E?style=for-the-badge&labelColor=07132D" alt="43">

<img src="docs/assets/ui/ticker-en.svg" alt="status" width="100%">
<img src="docs/assets/ui/pulse.svg" alt="" width="100%">

</div>

<a id="a-que"></a>

<img src="docs/assets/ui/section-en-1.svg" alt="WHAT IT IS" width="100%">

## ✨ What it is

**Virtual Office** is a 3D office with **43 AI agents** (CIRO + 3 area leads + 26 specialists + 13 in the YouTube Studio), a **Marketing & Video Studio** covering the whole creative process, and a **24/7 cycle**. It ships **blank**: it doesn't know who it works for until you tell it in a single file.

> Agents are **prompted profiles** (role, mission and routing keywords), not trained models. Everything they produce is a **proposal**: nothing is published or spent without human approval.

<img src="docs/assets/ui/stats-en.svg" alt="stats" width="100%">

<div align="center"><img src="docs/assets/oficina-3d.png" alt="3D" width="100%"><br><sub>The 3D office at work: areas, agents and the live task queue.</sub></div>

<a id="a-func"></a>

<img src="docs/assets/ui/section-en-2.svg" alt="WHAT'S INSIDE" width="100%">

## 🧩 What's inside

<table>
<tr><td width="50%"><img src="docs/assets/ui/feature-en-1.svg" width="100%"></td><td width="50%"><img src="docs/assets/ui/feature-en-2.svg" width="100%"></td></tr>
<tr><td width="50%"><img src="docs/assets/ui/feature-en-3.svg" width="100%"></td><td width="50%"><img src="docs/assets/ui/feature-en-4.svg" width="100%"></td></tr>
<tr><td width="50%"><img src="docs/assets/ui/feature-en-5.svg" width="100%"></td><td width="50%"><img src="docs/assets/ui/feature-en-6.svg" width="100%"></td></tr>
</table>

<img src="docs/assets/ui/section-en-3.svg" alt="HOW IT WORKS" width="100%">

## ⚡ How it works

<img src="docs/assets/ui/pipeline-en.svg" alt="pipeline" width="100%">

<a id="a-marcha"></a>

<img src="docs/assets/ui/section-en-4.svg" alt="GET STARTED" width="100%">

## 🚀 Get started

1. `npm install`
2. Copy `.env.example` to `.env.local` and fill in Supabase, `OWNER_EMAIL`, `CRON_SECRET` and at least one LLM key.
3. In Supabase → **SQL Editor**: run `supabase/oficina.sql`, then `insert into public.oficina_admins (email) values ('you@example.com');`
4. Create your user in Supabase Auth (same email as `OWNER_EMAIL`).
5. Edit **`src/oficina.config.ts`**: name, sector, audience, tone, website, city and colours.
6. `npm run dev` and open `/oficina`.

Tests: `npm test` · Types: `npm run typecheck`

<div align="center"><img src="docs/assets/video.webp" alt="VIRTUAL OFFICE" width="100%"></div>

<a id="a-arq"></a>

<img src="docs/assets/ui/section-en-5.svg" alt="ARCHITECTURE" width="100%">

## 🏗️ Architecture

The office is a Next.js (App Router) app. Agents are generated from `src/oficina.config.ts`, keep their state in Supabase and call the first available AI provider. A GitHub Actions workflow wakes the office every 15 minutes.

```mermaid
flowchart LR
  U(["👤 You"]) --> O["🏢 3D office<br>Next.js + three.js"]
  O --> C["🐐 CIRO<br>keyword routing"]
  C --> E["🧑‍💼 Leads and specialists"]
  E --> P["🤖 AI providers<br>Groq · Gemini · OpenRouter · Ollama"]
  E <--> S[("🗄️ Supabase<br>tasks · memory · auth")]
  G["⏱️ 24/7 cycle<br>GitHub Actions"] --> C
  E --> R{"✅ Proposal<br>you approve"}
  R --> U
```

<details>
<summary><b>🔁 24/7 cycle</b></summary>

On GitHub: repository variable `OFICINA_URL` (your domain) and secret `CRON_SECRET` (same as on the server). The workflow `.github/workflows/oficina-ciclo.yml` calls `/api/oficina/ciclo` every 15 minutes; without `OFICINA_URL` it is skipped, not failed.

</details>

<details>
<summary><b>🤖 AI providers</b></summary>

Free or paid AI providers (Groq, Gemini, OpenRouter, OpenAI-compatible, Ollama and others) and web search (Exa, Serper, Tavily). With `LLM_PROVIDER=free` it only uses free ones.

</details>


<a id="a-tec"></a>

<img src="docs/assets/ui/section-en-6.svg" alt="TECH STACK" width="100%">

## 🛠️ Tech stack

<p align="center">
<img src="https://img.shields.io/badge/Next.js-15%20%C2%B7%20App%20Router-000000?style=for-the-badge&labelColor=07132D&logo=nextdotjs&logoColor=white" alt="Next.js">
<img src="https://img.shields.io/badge/React-19-61DAFB?style=for-the-badge&labelColor=07132D&logo=react&logoColor=white" alt="React">
<img src="https://img.shields.io/badge/three.js-3D%20office-873DFF?style=for-the-badge&labelColor=07132D&logo=threedotjs&logoColor=white" alt="three.js">
<img src="https://img.shields.io/badge/TypeScript-5-3178C6?style=for-the-badge&labelColor=07132D&logo=typescript&logoColor=white" alt="TypeScript">
<img src="https://img.shields.io/badge/Supabase-auth%20%C2%B7%20Postgres-3ECF8E?style=for-the-badge&labelColor=07132D&logo=supabase&logoColor=white" alt="Supabase">
<img src="https://img.shields.io/badge/GitHub%20Actions-24%2F7%20cycle-2088FF?style=for-the-badge&labelColor=07132D&logo=githubactions&logoColor=white" alt="GitHub Actions">
<img src="https://img.shields.io/badge/Groq%20%C2%B7%20Gemini%20%C2%B7%20OpenRouter-free%20LLMs-FFB52E?style=for-the-badge&labelColor=07132D" alt="Groq · Gemini · OpenRouter">
<img src="https://img.shields.io/badge/Ollama-local%20AI-00D9FF?style=for-the-badge&labelColor=07132D&logo=ollama&logoColor=white" alt="Ollama">
<img src="https://img.shields.io/badge/Kenney-CC0%203D%20models-FF6B47?style=for-the-badge&labelColor=07132D" alt="Kenney">
</p>

<img src="docs/assets/ui/section-en-7.svg" alt="CUSTOMISE & INSTALL" width="100%">

## 🎛️ Customise & install

`src/oficina.config.ts` defines project, CEO, time zone, language and visual brand. All 43 agent prompts are generated from it. Names live in `nombresPropios.ts` and missions in `agentes.ts` (see [docs/AGENTES.md](docs/AGENTES.md)).

Install it inside another Next.js project:

```bash
node scripts/instalar.mjs /ruta/a/tu-proyecto
```

Copies the module without overwriting (use `--forzar` to force), adds `three` and `@supabase/supabase-js` and prints the next steps. Requires Next.js App Router with a `src/` folder, the `@/*` alias and `allowImportingTsExtensions`.

<a id="a-lic"></a>

<img src="docs/assets/ui/section-en-8.svg" alt="LICENSE & CREDITS" width="100%">

## 📜 License & credits

Licensed under **PolyForm Noncommercial 1.0.0**: use, study and adapt it for non-commercial purposes; for commercial use, write to **hola@islandcrew.es**. See [LICENSE](LICENSE).

<sub>Furniture 3D models are by Kenney (CC0), see `THIRD_PARTY/`. The goat images in `public/oficina` and `public/models/cabra` are artwork from the original office: replace them with your own if you redistribute.</sub>

<sub>If you use or adapt this project, please keep this credit and the license notice. Required Notice: Copyright (c) 2026 Maximiliano Olmos Sánchez (https://www.linkedin.com/in/maximiliano-olmos-sanchez/)</sub>

<img src="docs/assets/ui/pulse.svg" alt="" width="100%">

<div align="center">

<img src="public/oficina/cabra-direccion.png" width="140" alt="Island Crew">

Created by **[Maximiliano Olmos Sánchez](https://www.linkedin.com/in/maximiliano-olmos-sanchez/)** for Island Crew Marketing<br>
**hola@islandcrew.es** · <b>Made in the Canary Islands 🌴</b>

</div>
