"""Add the three real-data project cards right after the Alerta card (PT + EN). Safe to re-run."""
import json
import sys
from pathlib import Path

page = Path(sys.argv[1])
html = page.read_text(encoding="utf-8")

CARDS = [
    {
        "img": "radar-licitacoes-ro.png",
        "alt": ("Radar de Licitações: 312 compras abertas para proposta em Rondônia",
                "Procurement radar: 312 public purchases open for bids in Rondônia"),
        "ctx": ("Dados reais · atualiza todo dia", "Real data · updates every day"),
        "h3": ("Radar de Licitações RO", "Rondônia Procurement Radar"),
        "p": ("Todo dia, um robô lê as compras públicas de Rondônia no PNCP e separa por ramo, para pequenos negócios e MEIs acharem o que podem vender ao governo.",
              "Every day a bot reads Rondônia's public purchases from PNCP and sorts them by business branch, so small businesses can find what they can sell to the government."),
        "more": ("Busca e filtros por cidade, órgão, categoria e modalidade, prazo em destaque, link para o edital oficial e um feed RSS por ramo. Trata limites da API (HTTP 429) com espera e novas tentativas. 25 testes.",
                 "Search and filters by city, agency, category and modality, highlighted deadlines, a link to the official notice and an RSS feed per branch. Handles API limits (HTTP 429) with backoff and retries. 25 tests."),
        "demo": ("https://gabcrrstt.github.io/radar-licitacoes-ro/", "Ver licitações de hoje", "See today's tenders"),
        "code": "https://github.com/gabcrrstt/radar-licitacoes-ro",
        "chips": ["Python", "API PNCP"], "chips_v": ["GitHub Actions", "RSS", "pytest"],
    },
    {
        "img": "da-pra-sair-hoje.png",
        "alt": ("Dá pra sair hoje: qualidade do ar em Porto Velho e mapa de Rondônia",
                "Can I go out today: air quality in Porto Velho and a map of Rondônia"),
        "ctx": ("Dados reais · saúde · a cada 3 h", "Real data · health · every 3 h"),
        "h3": ("Dá pra sair hoje?", "Can I go out today?"),
        "p": ("Qualidade do ar e fumaça nas 52 cidades de Rondônia, com uma resposta simples e dicas para asmáticos, crianças, idosos e gestantes.",
              "Air quality and smoke in Rondônia's 52 cities, with a plain answer and advice for people with asthma, children, the elderly and pregnant women."),
        "more": ("Usa o PM2,5 do Open-Meteo (CAMS) e os focos de calor do INPE, classificados pela CONAMA 506/2024 e pela OMS 2021. Previsão de 3 dias, mapa do estado e histórico. 29 testes.",
                 "Uses PM2.5 from Open-Meteo (CAMS) and INPE hotspots, classified by CONAMA 506/2024 and WHO 2021. 3-day forecast, state map and history. 29 tests."),
        "demo": ("https://gabcrrstt.github.io/da-pra-sair-hoje/", "Ver o ar de hoje", "See today's air"),
        "code": "https://github.com/gabcrrstt/da-pra-sair-hoje",
        "chips": ["Python", "Open-Meteo", "INPE"], "chips_v": ["Leaflet", "GitHub Actions"],
    },
    {
        "img": "combustivel-ro.png",
        "alt": ("Combustível RO: postos mais baratos de Porto Velho pela pesquisa da ANP",
                "Combustível RO: cheapest stations in Porto Velho from the ANP survey"),
        "ctx": ("Dados reais · atualiza toda semana", "Real data · updates weekly"),
        "h3": ("Combustível RO", "Combustível RO"),
        "p": ("Onde o combustível está mais barato em Rondônia, posto a posto, e como o preço mudou na semana, com a calculadora gasolina ou etanol.",
              "Where fuel is cheapest in Rondônia, station by station, and how prices changed this week, with a petrol-or-ethanol calculator."),
        "more": ("Lê as planilhas do levantamento semanal da ANP, com ranking por cidade, médias da cidade e do estado e um histórico de 214 semanas. Só faz commit quando sai uma semana nova. 13 testes.",
                 "Reads the ANP weekly survey spreadsheets: ranking per city, city and state averages and a 214-week history. Commits only when a new week is published. 13 tests."),
        "demo": ("https://gabcrrstt.github.io/combustivel-ro/", "Ver preços", "See prices"),
        "code": "https://github.com/gabcrrstt/combustivel-ro",
        "chips": ["Python", "ANP"], "chips_v": ["pandas", "GitHub Actions"],
    },
]

tr = {}
blocks = []
for c in CARDS:
    if f"assets/covers/{c['img']}" in html:
        continue
    for k in ("alt", "ctx", "h3", "p", "more"):
        tr[c[k][0]] = c[k][1]
    url, pt, en = c["demo"]
    tr[pt] = en
    links = (f'<a class="demo live" href="{url}" target="_blank" rel="noopener"><span>{pt}</span> ▶</a>'
             f'<a href="{c["code"]}" target="_blank" rel="noopener"><span>Código no GitHub</span> ↗</a>')
    chips = "".join(f'<span class="chip">{x}</span>' for x in c["chips"]) + "".join(
        f'<span class="chip v">{x}</span>' for x in c["chips_v"])
    blocks.append(f"""      <article class="card">
        <img class="cover" src="assets/covers/{c['img']}" alt="{c['alt'][0]}" width="1200" height="630" loading="lazy">
        <span class="ctx">{c['ctx'][0]}</span>
        <h3>{c['h3'][0]}</h3>
        <p>{c['p'][0]}</p>
        <p class="more">{c['more'][0]}</p>
        <div class="links">{links}</div>
        <div class="comps"><span>Competências</span><div class="chips">
          {chips}
        </div></div>
        <button class="know" type="button" aria-expanded="false">Saber mais <span class="arr">→</span></button>
      </article>

""")

if blocks:
    a = html.index("assets/covers/alerta.png")
    end = html.index("</article>", a) + len("</article>\n")
    html = html[:end] + "\n" + "".join(blocks) + html[end:].lstrip("\n")

s = html.index("const translations = ") + len("const translations = ")
e = html.index("};", s) + 1
table = json.loads(html[s:e])
table.update(tr)
html = html[:s] + json.dumps(table, ensure_ascii=False) + html[e:]
page.write_text(html, encoding="utf-8")
print("added", len(blocks))
