"""Add three project cards to the portfolio site, after the Alerta card (PT + EN). Safe to re-run."""
import json
import sys
from pathlib import Path

page = Path(sys.argv[1])
html = page.read_text(encoding="utf-8")

CARDS = [
    {
        "img": "frota-aberta.png",
        "alt": ("Painel da Frota Aberta: gasto com combustível por mês e km por veículo",
                "Frota Aberta dashboard: fuel spending per month and km per vehicle"),
        "ctx": ("Full-stack · projeto aberto", "Full-stack · open project"),
        "h3": ("Frota Aberta", "Frota Aberta"),
        "p": ("Sistema de gestão de frota escrito do zero: login com papéis (admin, gestor e motorista), pedidos de viagem com aprovação, abastecimentos e painel de gastos.",
              "Fleet management system written from scratch: login with roles (admin, manager, driver), trip requests with approval, fuel records and a spending dashboard."),
        "more": ("API em Node.js e TypeScript com PostgreSQL, validação com zod e JWT; frontend em React; tudo sobe com docker compose. A demo roda no navegador com dados fictícios. 28 testes e CI no GitHub Actions.",
                 "Node.js and TypeScript API with PostgreSQL, zod validation and JWT; React frontend; everything starts with docker compose. The demo runs in the browser with fictional data. 28 tests and CI on GitHub Actions."),
        "demo": ("https://gabcrrstt.github.io/frota-aberta/", "Abrir demo", "Open demo"),
        "code": "https://github.com/gabcrrstt/frota-aberta",
        "chips": ["React", "TypeScript", "Node.js"], "chips_v": ["PostgreSQL", "Docker", "Vitest"],
    },
    {
        "img": "observabilidade-robos.png",
        "alt": ("Dashboard do OpenObserve com jobs, erros e duração dos robôs",
                "OpenObserve dashboard with bot jobs, errors and duration"),
        "ctx": ("Observabilidade · DevOps", "Observability · DevOps"),
        "h3": ("Observabilidade para robôs", "Observability for bots"),
        "p": ("Kit pronto para vigiar robôs Python que rodam sozinhos em muitas máquinas: traces, métricas e logs com OpenTelemetry, enviados ao OpenObserve.",
              "Ready-made kit to watch Python bots that run unattended on many machines: traces, metrics and logs with OpenTelemetry, sent to OpenObserve."),
        "more": ("Um robô de exemplo com retentativas e falhas simuladas, o OpenTelemetry Collector, o OpenObserve, um dashboard e um alerta prontos, tudo num docker compose. Testado com a stack rodando.",
                 "A sample bot with retries and simulated failures, the OpenTelemetry Collector, OpenObserve, a ready dashboard and alert, all in one docker compose. Tested with the stack running."),
        "demo": None,
        "code": "https://github.com/gabcrrstt/observabilidade-robos",
        "chips": ["Python", "OpenTelemetry"], "chips_v": ["OpenObserve", "Docker", "pytest"],
    },
    {
        "img": "chatbot-upa.png",
        "alt": ("Chatbot de UPA com aviso de demonstração e botões de resposta rápida",
                "Emergency unit chatbot with a demo notice and quick-reply buttons"),
        "ctx": ("Chatbot · acessibilidade", "Chatbot · accessibility"),
        "h3": ("Chatbot de UPA", "Emergency unit chatbot"),
        "p": ("Assistente de uma UPA fictícia: quem está de plantão agora, tempo de espera por cor de risco, documentos, endereço e pedidos com número de protocolo.",
              "Assistant for a fictional emergency unit: who is on duty now, waiting time by risk color, documents, address and requests with a protocol number."),
        "more": ("O motor de conversa em TypeScript entende erros de digitação e acentos e tem um fluxo de pedido em etapas. A interface é acessível por teclado e leitor de tela. 59 testes, e a demo roda inteira no navegador.",
                 "The TypeScript conversation engine handles typos and accents and has a step-by-step request flow. The interface works with keyboard and screen readers. 59 tests, and the demo runs entirely in the browser."),
        "demo": ("https://gabcrrstt.github.io/chatbot-upa/", "Conversar com o chatbot", "Chat with the bot"),
        "code": "https://github.com/gabcrrstt/chatbot-upa",
        "chips": ["TypeScript", "React"], "chips_v": ["Vitest", "Acessibilidade"],
    },
]

tr = {}
blocks = []
for c in CARDS:
    if f"assets/covers/{c['img']}" in html:
        continue
    for k in ("alt", "ctx", "h3", "p", "more"):
        tr[c[k][0]] = c[k][1]
    links = ""
    if c["demo"]:
        url, pt, en = c["demo"]
        tr[pt] = en
        links += f'<a class="demo live" href="{url}" target="_blank" rel="noopener"><span>{pt}</span> ▶</a>'
    links += f'<a href="{c["code"]}" target="_blank" rel="noopener"><span>Código no GitHub</span> ↗</a>'
    chips = "".join(f'<span class="chip">{x}</span>' for x in c["chips"]) + "".join(f'<span class="chip v">{x}</span>' for x in c["chips_v"])
    blocks.append(f"""      <article class="card">
        <img class="cover" src="assets/covers/{c['img']}" alt="{c['alt'][0]}" width="1280" height="800" loading="lazy">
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
tr["Acessibilidade"] = "Accessibility"

if blocks:
    anchor = 'assets/covers/alerta.png'
    a = html.index(anchor)
    end = html.index("</article>", a) + len("</article>\n")
    html = html[:end] + "\n" + "".join(blocks) + html[end:].lstrip("\n")

# live demo links of other origins keep their own href (the language script only rewrites the alerta one)
html = html.replace(
    "document.querySelectorAll('a.demo.live').forEach(a => a.setAttribute('href', 'https://gabcrrstt.github.io/alerta-queimadas/' + (lang === 'en' ? '?lang=en' : '')));",
    "document.querySelectorAll('a.demo.live[href*=\"alerta-queimadas\"]').forEach(a => a.setAttribute('href', 'https://gabcrrstt.github.io/alerta-queimadas/' + (lang === 'en' ? '?lang=en' : '')));",
)

s = html.index("const translations = ") + len("const translations = ")
e = html.index("};", s) + 1
table = json.loads(html[s:e])
table.update(tr)
html = html[:s] + json.dumps(table, ensure_ascii=False) + html[e:]
page.write_text(html, encoding="utf-8")
print("added", len(blocks))
