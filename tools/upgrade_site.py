"""One-off edits to index.html: social preview tags, résumé buttons, card links,
the open source section and the wildfire demo link. Safe to re-run."""

import json
from pathlib import Path

PAGE = Path(__file__).resolve().parents[1] / "index.html"
html = PAGE.read_text(encoding="utf-8")
added = {}  # Portuguese text -> English text, merged into the translations table


def once(marker, old, new):
    """Replace old with new unless marker is already in the page."""
    global html
    if marker in html:
        return
    if old not in html:
        raise SystemExit(f"anchor not found: {old[:70]}")
    html = html.replace(old, new, 1)


# 0. PALOMAKOBA card: keep the author's wording, one line per paragraph so the translator matches it
PALO = {
    """<p>Participação em projeto de desenvolvimento
  tecnológico envolvendo Android Open Source Project
  (AOSP), com utilização de Java. </p>""":
    ("Participação em projeto de desenvolvimento tecnológico envolvendo Android Open Source Project (AOSP), com utilização de Java.",
     "Took part in a technology development project with the Android Open Source Project (AOSP), using Java."),
    """<p> Atuação em atividades de customização do sistema
  Android, incluindo implementação de restrições
  relacionadas à interface e à funcionalidade de Wi-Fi.</p>""":
    ("Atuação em atividades de customização do sistema Android, incluindo implementação de restrições relacionadas à interface e à funcionalidade de Wi-Fi.",
     "Worked on customizing the Android system, including restrictions on the user interface and on the Wi-Fi feature."),
}
for old, (pt, en) in PALO.items():
    if old in html:
        html = html.replace(old, f"<p>{pt}</p>", 1)
    added[pt] = en
added["Projeto PALOMAKOBA -- UNIR, Motorola e Instituto Eldorado"] = "PALOMAKOBA Project — UNIR, Motorola and Instituto Eldorado"

# 1. social preview (Open Graph / Twitter) + canonical
once('property="og:image"', '<link rel="icon" href="data:,">', """<link rel="icon" href="data:,">
<link rel="canonical" href="https://gabcrrstt.github.io/">
<meta property="og:type" content="website">
<meta property="og:url" content="https://gabcrrstt.github.io/">
<meta property="og:title" content="Gabrielly Cristine — Portfólio">
<meta property="og:description" content="Desenvolvedora de software: dados, automação e IA. Python, React, TypeScript, Node.js e SQL.">
<meta property="og:image" content="https://gabcrrstt.github.io/assets/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="pt_BR">
<meta property="og:locale:alternate" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://gabcrrstt.github.io/assets/og.png">""")

# 2. CSS for card links, résumé button and the open source list
once(".card .links{", "/* skills */", """.card .links{display:flex;flex-wrap:wrap;gap:8px;margin-top:4px}
.card .links a{display:inline-flex;align-items:center;gap:6px;font:600 14px "IBM Plex Sans";color:var(--ink);text-decoration:none;padding:7px 12px;border-radius:999px;border:1px solid var(--line);background:rgba(7,11,22,.45)}
.card .links a:hover{border-color:var(--teal);color:var(--teal)}
.card .links a.demo{border-color:rgba(244,114,182,.5);background:rgba(244,114,182,.1)}
.card .links .private{font:500 13px "JetBrains Mono",monospace;color:var(--faint);padding:7px 2px}
.oss-intro{color:var(--muted);max-width:760px;margin:0 0 18px}
.oss-list{display:grid;gap:10px}
.oss-item{display:grid;grid-template-columns:auto 1fr auto;gap:14px;align-items:center;text-decoration:none;color:var(--ink);background:linear-gradient(165deg,var(--panel2),var(--panel));border:1px solid var(--line);border-radius:14px;padding:14px 16px}
.oss-item:hover{border-color:rgba(167,139,250,.55)}
.oss-item .repo{font:600 13px "JetBrains Mono",monospace;color:var(--teal)}
.oss-item .title{display:block;color:var(--muted);font-size:15px;margin-top:2px}
.oss-item .state{font:600 12px "JetBrains Mono",monospace;padding:5px 10px;border-radius:999px;white-space:nowrap}
.oss-item .state.open{color:var(--amber);background:rgba(245,192,105,.12)}
.oss-item .state.merged{color:var(--teal);background:rgba(45,212,191,.12)}
.oss-item .ico{font-size:20px}
.oss-more{margin-top:14px;color:var(--muted);font-size:15px}
@media (max-width:760px){.oss-item{grid-template-columns:1fr auto}.oss-item .ico{display:none}}

/* skills */""")

# 3. résumé buttons (hero and contact); the href follows the language in the script below
CV_BTN = '<a class="btn btn-ghost cv-link" href="assets/cv/curriculo-gabrielly-cristine.pdf" download>Baixar currículo</a>'
added["Baixar currículo"] = "Download résumé"
once("cv-link", '      <a class="btn btn-primary" href="#projetos">Ver projetos</a>',
     '      <a class="btn btn-primary" href="#projetos">Ver projetos</a>\n      ' + CV_BTN)
if html.count("cv-link") < 2:
    old = '        <button class="btn btn-ghost" type="button" id="copyEmail">Copiar e-mail</button>'
    if old not in html:
        raise SystemExit("contact anchor not found")
    html = html.replace(old, "        " + CV_BTN + "\n" + old, 1)

# 4. links on each project card (inserted right before the "Competências" block)
CARD_LINKS = {
    "Previsão de queimadas em Rondônia": [
        ('demo', "queimadas/", "Abrir demo interativa", "Open interactive demo"),
        ('', "https://github.com/gabcrrstt/TCC-QUEIMADAS", "Código no GitHub", "Code on GitHub"),
    ],
    "IA para imagens médicas": [
        ('', "https://github.com/gabcrrstt/Auxilio-ao-diagnostico-de-fraturas-por-fragilidade-ossea-lombar-usando-aprendizado-de-maquina",
         "Código e resultados", "Code and results"),
        ('', "https://github.com/gabcrrstt/Auxilio-ao-diagnostico-de-fraturas-por-fragilidade-ossea-lombar-usando-aprendizado-de-maquina/blob/main/Relat%C3%B3rio_Final_Pibic.pdf",
         "Relatório final (PDF)", "Final report (PDF)"),
    ],
    "Automações de dados públicos": [("private", "", "Código privado da empresa", "Private company code")],
    "Sistema de gestão da frota da UNIR": [("private", "", "Sistema interno da UNIR", "UNIR internal system")],
    "Servidor SIP2 para a biblioteca": [("private", "", "Sistema interno da UNIR", "UNIR internal system")],
    "Projeto PALOMAKOBA -- UNIR, Motorola e Instituto Eldorado": [("private", "", "Projeto com a Motorola, código fechado", "Motorola project, closed source")],
}
for title, links in CARD_LINKS.items():
    h3 = f"<h3>{title}</h3>"
    start = html.index(h3)
    comps = html.index('<div class="comps">', start)
    if 'class="links"' in html[start:comps]:
        continue
    parts = []
    for kind, href, pt, en in links:
        added[pt] = en
        if kind == "private":
            parts.append(f'<span class="private"><span aria-hidden="true">🔒</span> <span>{pt}</span></span>')
        else:
            ext = "" if href.startswith("queimadas") else ' target="_blank" rel="noopener"'
            cls = ' class="demo"' if kind == "demo" else ""
            icon = "▶" if kind == "demo" else "↗"
            parts.append(f'<a{cls} href="{href}"{ext}><span>{pt}</span> {icon}</a>')
    block = '<div class="links">' + "".join(parts) + "</div>\n        "
    html = html[:comps] + block + html[comps:]

# 5. open source section (after projects) + nav link
OSS = """  <!-- OPEN SOURCE -->
  <section id="opensource" class="reveal">
    <div class="sec-head"><span class="mini m-proj" aria-hidden="true"></span><h2>Open Source</h2><span class="rule"></span></div>
    <p class="oss-intro">Contribuições em projetos abertos de outras pessoas. Esta lista se atualiza sozinha a partir dos meus pull requests públicos no GitHub.</p>
    <div class="oss-list" id="ossList">
      <a class="oss-item" href="https://github.com/pytest-dev/pytest/pull/15713" target="_blank" rel="noopener"><span class="ico">🧪</span><span><span class="repo">pytest-dev/pytest #15713</span><span class="title">doctest: report unknown doctest_optionflags as a usage error</span></span><span class="state open">open</span></a>
      <a class="oss-item" href="https://github.com/okfn-brasil/querido-diario/pull/1619" target="_blank" rel="noopener"><span class="ico">📰</span><span><span class="repo">okfn-brasil/querido-diario #1619</span><span class="title">fix(rj_barra_mansa): baixa um diário por vez para evitar página de transferência em andamento</span></span><span class="state open">open</span></a>
      <a class="oss-item" href="https://github.com/openobserve/openobserve-docs/pull/745" target="_blank" rel="noopener"><span class="ico">📈</span><span><span class="repo">openobserve/openobserve-docs #745</span><span class="title">docs: explain variables in Markdown and HTML panels</span></span><span class="state open">open</span></a>
    </div>
    <p class="oss-more"><a href="https://github.com/pulls?q=is%3Apr+author%3Agabcrrstt+-user%3Agabcrrstt+is%3Apublic" target="_blank" rel="noopener">Ver todos no GitHub ↗</a></p>
  </section>

  <!-- SKILLS -->"""
added.update({
    "Contribuições em projetos abertos de outras pessoas. Esta lista se atualiza sozinha a partir dos meus pull requests públicos no GitHub.":
        "Contributions to other people's open source projects. This list updates itself from my public pull requests on GitHub.",
    "Ver todos no GitHub ↗": "See all on GitHub ↗",
    "Open Source": "Open Source",
})
once('id="opensource"', "  <!-- SKILLS -->", OSS)
once('href="#opensource"', '    <a href="#projetos">Projetos</a>\n',
     '    <a href="#projetos">Projetos</a>\n    <a href="#opensource">Open Source</a>\n')

# 6. script: résumé href, demo language, live open source list
SCRIPT = """<script>
/* résumé link, demo language and the live open source list */
(() => {
  const CV = { pt: 'assets/cv/curriculo-gabrielly-cristine.pdf', en: 'assets/cv/resume-gabrielly-cristine.pdf' };
  const STATE = { pt: { open: 'em revisão', merged: 'aceito' }, en: { open: 'in review', merged: 'merged' } };
  const ICONS = { pytest: '🧪', 'querido-diario': '📰', 'openobserve-docs': '📈', openobserve: '📈' };
  let prs = null;
  const current = () => window.portfolioLang === 'en' ? 'en' : 'pt';

  function renderOss(lang) {
    const box = document.getElementById('ossList');
    if (!box) return;
    box.querySelectorAll('.state').forEach(s => {
      const k = s.classList.contains('merged') ? 'merged' : 'open';
      s.textContent = STATE[lang][k];
    });
    if (!prs || !prs.length) return;
    box.innerHTML = '';
    prs.forEach(pr => {
      const repo = pr.repository_url.split('/').slice(-2).join('/');
      const merged = !!(pr.pull_request && pr.pull_request.merged_at);
      const a = document.createElement('a');
      a.className = 'oss-item'; a.href = pr.html_url; a.target = '_blank'; a.rel = 'noopener';
      const ico = document.createElement('span'); ico.className = 'ico'; ico.textContent = ICONS[repo.split('/')[1]] || '🌱';
      const mid = document.createElement('span');
      const r = document.createElement('span'); r.className = 'repo'; r.textContent = `${repo} #${pr.number}`;
      const t = document.createElement('span'); t.className = 'title'; t.textContent = pr.title;
      mid.append(r, t);
      const st = document.createElement('span'); st.className = 'state ' + (merged ? 'merged' : 'open');
      st.textContent = STATE[lang][merged ? 'merged' : 'open'];
      a.append(ico, mid, st);
      box.appendChild(a);
    });
  }

  function update() {
    const lang = current();
    document.querySelectorAll('.cv-link').forEach(a => a.setAttribute('href', CV[lang]));
    document.querySelectorAll('a.demo').forEach(a => a.setAttribute('href', lang === 'en' ? 'queimadas/?lang=en' : 'queimadas/'));
    renderOss(lang);
  }

  document.querySelectorAll('.lang-btn').forEach(b => b.addEventListener('click', () => setTimeout(update, 0)));
  update();

  const q = encodeURIComponent('is:pr author:gabcrrstt -user:gabcrrstt is:public');
  fetch(`https://api.github.com/search/issues?q=${q}&sort=created&order=desc&per_page=30`)
    .then(r => r.ok ? r.json() : Promise.reject(r.status))
    .then(d => {
      // keep open and merged pull requests; skip the ones closed without merge
      prs = d.items.filter(p => p.state === 'open' || (p.pull_request && p.pull_request.merged_at)).slice(0, 8);
      renderOss(current());
    })
    .catch(() => {});  // offline or rate limited: the static list above stays
})();
</script>
</body>"""
once("renderOss", "</body>", SCRIPT)

# 7. merge the new strings into the translations table
start = html.index("const translations = ") + len("const translations = ")
end = html.index("};", start) + 1
table = json.loads(html[start:end])
table.update(added)
html = html[:start] + json.dumps(table, ensure_ascii=False) + html[end:]

PAGE.write_text(html, encoding="utf-8")
print("ok")
