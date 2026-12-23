"""Rewrite the IFRO Cidades Inteligentes experience (PT + EN) and make the scroll reveal fail-safe."""

import json
from pathlib import Path

PAGE = Path(__file__).resolve().parents[1] / "index.html"
html = PAGE.read_text(encoding="utf-8")

OLD = "Desenvolvimento web do projeto com React, Node.js, TypeScript e Python."
BULLETS = [
    ("Desenvolvimento e manutenção de aplicações web utilizando React, TypeScript, Node.js e Python.",
     "Developed and maintained web applications with React, TypeScript, Node.js and Python."),
    ("Desenvolvimento e integração de APIs REST e comunicação entre frontend, backend e diferentes serviços.",
     "Built and integrated REST APIs and the communication between frontend, backend and other services."),
    ("Desenvolvimento de soluções digitais voltadas à área de saúde pública.",
     "Built digital solutions for public health."),
    ("Participação no desenvolvimento de funcionalidades de chatbot para a UPA de Ariquemes, permitindo aos usuários consultar informações sobre disponibilidade de médicos, esclarecer dúvidas e realizar solicitações relacionadas ao atendimento.",
     "Helped build chatbot features for the Ariquemes emergency care unit (UPA), letting users check which doctors are available, get answers to questions and make requests about their care."),
    ("Implementação de interfaces, integração com APIs e tratamento dos dados recebidos pelas aplicações.",
     "Implemented interfaces, integrated APIs and handled the data the applications received."),
    ("Investigação de problemas, testes, correções e implementação de melhorias nos sistemas.",
     "Investigated problems, tested, fixed bugs and implemented improvements in the systems."),
    ("Participação em equipe multidisciplinar de desenvolvimento e apoio à documentação técnica dos projetos.",
     "Worked in a multidisciplinary development team and helped write the projects' technical documentation."),
]

old_li = f"        <li>{OLD}</li>\n"
if old_li in html:
    html = html.replace(old_li, "".join(f"        <li>{pt}</li>\n" for pt, _ in BULLETS), 1)

# Fail-safe reveal: hide sections only while the page script is running (html.js), and show
# them all if any script error happens, so a blocked or broken script never hides content.
HEAD = """<script>document.documentElement.classList.add('js');
window.addEventListener('error',function(){document.documentElement.classList.remove('js')});</script>
"""
if "classList.add('js')" not in html:
    html = html.replace("<title>", HEAD + "<title>", 1)
    html = html.replace(".reveal{opacity:0;transform:translateY(22px);", ".js .reveal{opacity:0;transform:translateY(22px);", 1)
    html = html.replace(".reveal.in{opacity:1;transform:none}", ".js .reveal.in{opacity:1;transform:none}", 1)

start = html.index("const translations = ") + len("const translations = ")
end = html.index("};", start) + 1
table = json.loads(html[start:end])
table.pop(OLD, None)
table.update(dict(BULLETS))
html = html[:start] + json.dumps(table, ensure_ascii=False) + html[end:]
PAGE.write_text(html, encoding="utf-8")
print("ok")
