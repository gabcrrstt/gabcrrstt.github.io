"""Add the Alerta de Queimadas card as the first project card (safe to re-run)."""

import json
from pathlib import Path

PAGE = Path(__file__).resolve().parents[1] / "index.html"
html = PAGE.read_text(encoding="utf-8")

TEXT = {
    "Projeto vivo · atualiza todo dia": "Live project · updates every day",
    "Alerta de Queimadas · Porto Velho": "Wildfire Alert · Porto Velho",
    "Todo dia, um robô baixa os focos novos do INPE e prevê quantos focos de queimada Porto Velho terá no dia seguinte. A previsão sai num site e, em risco alto, num alerta no Telegram.":
        "Every day a bot downloads INPE's new hotspots and forecasts how many fire hotspots Porto Velho will have the next day. The forecast goes to a website and, when the risk is high, to a Telegram alert.",
    "No teste com 874 dias que o modelo não viu, ele erra em média 63 focos por dia, contra 67,4 da regra “amanhã igual a hoje”, com R² de 0,813. Os dados de 2015 a hoje são montados do mesmo jeito do meu TCC, com testes automáticos e GitHub Actions.":
        "On a test of 874 days the model never saw, its mean error is 63 hotspots a day, against 67.4 for the rule “tomorrow equals today”, with an R² of 0.813. The 2015-to-today data is built the same way as in my thesis, with automated tests and GitHub Actions.",
    "Ver previsão de hoje": "See today's forecast",
    "Previsão diária de focos de queimada em Porto Velho: modelo erra 63 focos por dia contra 67,4 da regra simples":
        "Daily fire hotspot forecast for Porto Velho: the model's error is 63 hotspots a day against 67.4 for the simple rule",
}

CARD = """      <article class="card">
        <img class="cover" src="assets/covers/alerta.png" alt="Previsão diária de focos de queimada em Porto Velho: modelo erra 63 focos por dia contra 67,4 da regra simples" width="1200" height="630" loading="lazy">
        <span class="ctx">Projeto vivo · atualiza todo dia</span>
        <h3>Alerta de Queimadas · Porto Velho</h3>
        <p>Todo dia, um robô baixa os focos novos do INPE e prevê quantos focos de queimada Porto Velho terá no dia seguinte. A previsão sai num site e, em risco alto, num alerta no Telegram.</p>
        <p class="more">No teste com 874 dias que o modelo não viu, ele erra em média 63 focos por dia, contra 67,4 da regra “amanhã igual a hoje”, com R² de 0,813. Os dados de 2015 a hoje são montados do mesmo jeito do meu TCC, com testes automáticos e GitHub Actions.</p>
        <div class="links"><a class="demo live" href="https://gabcrrstt.github.io/alerta-queimadas/"><span>Ver previsão de hoje</span> ▶</a><a href="https://github.com/gabcrrstt/alerta-queimadas" target="_blank" rel="noopener"><span>Código no GitHub</span> ↗</a></div>
        <div class="comps"><span>Competências</span><div class="chips">
          <span class="chip">Python</span><span class="chip">scikit-learn</span><span class="chip">Pandas</span><span class="chip v">GitHub Actions</span><span class="chip v">pytest</span><span class="chip v">GitHub Pages</span>
        </div></div>
        <button class="know" type="button" aria-expanded="false">Saber mais <span class="arr">→</span></button>
      </article>

"""

if "assets/covers/alerta.png" not in html:
    anchor = '<section id="projetos" class="reveal">'
    start = html.index(anchor)
    grid = html.index('<div class="grid">', start) + len('<div class="grid">\n')
    html = html[:grid] + "\n" + CARD + html[grid:].lstrip("\n")

# the demo-link language switch in the page script targets a.demo; keep the live card pointing at its own page
html = html.replace(
    "document.querySelectorAll('a.demo').forEach(a => a.setAttribute('href', lang === 'en' ? 'queimadas/?lang=en' : 'queimadas/'));",
    "document.querySelectorAll('a.demo:not(.live)').forEach(a => a.setAttribute('href', lang === 'en' ? 'queimadas/?lang=en' : 'queimadas/'));\n"
    "    document.querySelectorAll('a.demo.live').forEach(a => a.setAttribute('href', 'https://gabcrrstt.github.io/alerta-queimadas/' + (lang === 'en' ? '?lang=en' : '')));",
)

start = html.index("const translations = ") + len("const translations = ")
end = html.index("};", start) + 1
table = json.loads(html[start:end])
table.update(TEXT)
html = html[:start] + json.dumps(table, ensure_ascii=False) + html[end:]
PAGE.write_text(html, encoding="utf-8")
print("ok")
