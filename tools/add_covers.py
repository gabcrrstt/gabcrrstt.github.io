"""Insert the cover images into the project cards of index.html (run once; safe to re-run)."""

import json
import re
from pathlib import Path

PAGE = Path(__file__).resolve().parents[1] / "index.html"

# card title (Portuguese, as written in the page) -> (cover file, alt PT, alt EN)
COVERS = {
    "Previsão de queimadas em Rondônia": (
        "queimadas.png",
        "Gráfico de focos de queimada reais e previstos; R² 0,788 com Random Forest",
        "Chart of real and predicted fire hotspots; R² 0.788 with Random Forest",
    ),
    "IA para imagens médicas": (
        "imagens-medicas.png",
        "Acurácia média de 9 métodos de segmentação; FastCleverSeg2 com 87,5%",
        "Mean accuracy of 9 segmentation methods; FastCleverSeg2 at 87.5%",
    ),
    "Automações de dados públicos": (
        "automacoes.png",
        "Fluxo: CNPJ, robôs, portais das prefeituras e da Receita, PDFs e logs no OpenObserve",
        "Flow: CNPJ, bots, city hall and Federal Revenue portals, PDFs and logs in OpenObserve",
    ),
    "Sistema de gestão da frota da UNIR": (
        "dti-frotas.png",
        "Do trabalho manual a um sistema web: React e Node.js com TypeScript, API REST, PostgreSQL e MySQL, e dashboards",
        "From manual work to a web system: React and Node.js with TypeScript, REST API, PostgreSQL and MySQL, and dashboards",
    ),
    "Servidor SIP2 para a biblioteca": (
        "sip2.png",
        "Fluxo: leitor RFID, servidor SIP2 em Python e SIGAA",
        "Flow: RFID reader, Python SIP2 server and SIGAA",
    ),
    "PALOMAKOBA": (
        "palomakoba.png",
        "Camadas do Android: apps, framework em Java, AOSP e kernel Linux",
        "Android layers: apps, Java framework, AOSP and Linux kernel",
    ),
}

CSS = """.card .cover{display:block;width:calc(100% + 52px);max-width:none;margin:-26px -26px 6px;height:auto;aspect-ratio:2/1;object-fit:cover;border-radius:var(--radius) var(--radius) 0 0;border-bottom:1px solid var(--line);background:var(--bg2)}
"""

ALT_JS = """    document.querySelectorAll('img[alt]').forEach(el=>{
      if(!originalAttrs.has(el)) originalAttrs.set(el,el.getAttribute('alt'));
      const base=originalAttrs.get(el);
      const dict=to==='en'?translations:reverse;
      if(base) el.setAttribute('alt',dict[base]||base);
    });
"""

html = PAGE.read_text(encoding="utf-8")

if ".card .cover{" not in html:
    html = html.replace("/* skills */", CSS + "\n/* skills */", 1)

for title, (file, alt_pt, alt_en) in COVERS.items():
    if f"assets/covers/{file}" in html:
        continue
    pattern = re.compile(r'(<article class="card">\n)(\s*)(<span class="ctx">[^<]*</span>\n\s*<h3>' + re.escape(title.replace("&", "&amp;")) + r"</h3>)")
    img = f'<img class="cover" src="assets/covers/{file}" alt="{alt_pt}" width="1200" height="600" loading="lazy">'
    html, n = pattern.subn(lambda m: m.group(1) + m.group(2) + img + "\n" + m.group(2) + m.group(3), html, count=1)
    if n != 1:
        raise SystemExit(f"card not found: {title}")
    key = '"E-mail copiado!": "Email copied!"'
    if key not in html:
        raise SystemExit("translations anchor not found")
    pair = f"{json.dumps(alt_pt, ensure_ascii=False)}: {json.dumps(alt_en, ensure_ascii=False)}"
    html = html.replace(key, f"{key}, {pair}", 1)

if "querySelectorAll('img[alt]')" not in html:
    anchor = "    document.querySelectorAll('.lang-btn').forEach(btn=>{\n      const active"
    if anchor not in html:
        raise SystemExit("translate() anchor not found")
    html = html.replace(anchor, ALT_JS + anchor, 1)

PAGE.write_text(html, encoding="utf-8")
print("ok")
