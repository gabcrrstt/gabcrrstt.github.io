<p align="center"><img src="assets/og.png" alt="Portfólio de Gabrielly Cristine" width="100%"/></p>

<h1 align="center">🌐 Portfólio — Gabrielly Cristine</h1>

<p align="center">Site estático e bilíngue (PT/EN) com meus projetos, experiência, currículo e contribuições open source. <a href="https://gabcrrstt.github.io/">gabcrrstt.github.io</a></p>

<p align="center">
  <img src="https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white" alt="HTML5"/>
  <img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black" alt="JavaScript"/>
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/GitHub%20Pages-2e8b57?style=flat-square" alt="GitHub Pages"/>
</p>

<details>
<summary>🇺🇸 English summary</summary>

Personal portfolio of Gabrielly Cristine, a Computer Science graduate from UNIR (Porto Velho, Brazil), published with GitHub Pages at https://gabcrrstt.github.io/. It is a single bilingual (Portuguese/English) `index.html` with project cards and cover images, an open source section that loads my public pull requests from the GitHub API, and downloadable résumé PDFs. It also hosts a wildfire demo for Porto Velho (`queimadas/`) whose data comes from a Python script, and the scripts that generate the cover images.

</details>

## 📌 Sobre

Meu portfólio profissional, publicado no GitHub Pages em **https://gabcrrstt.github.io/**. É uma página única, sem etapa de build, em português e inglês com troca de idioma. Reúne experiência, habilidades, projetos e contribuições open source.

## ✨ O que tem aqui

| Pasta / arquivo | O que faz |
|---|---|
| `index.html` | Site completo, bilíngue PT/EN: experiência, especialidades, projetos, habilidades e contato. |
| Cartões de projeto | Cada projeto tem uma capa em `assets/covers/` (alerta, queimadas, imagens médicas, automações, DTI/frotas, SIP2, Palomakoba). |
| Seção open source | Carrega no navegador, pela API do GitHub, as minhas pull requests públicas abertas ou aceitas em repositórios de outras pessoas. Se a API falhar, a lista estática continua. |
| `queimadas/` | Demo de queimadas em Porto Velho: focos do INPE de 2015 a 2025 e a previsão diária de um modelo Random Forest, em gráficos interativos. Os dados vêm de `queimadas/data.json`. |
| `tools/queimadas/build_data.py` | Gera `queimadas/data.json` com o mesmo modelo do TCC (Random Forest com grid search e divisão temporal 80/20). |
| `tools/covers.py` | Gera as capas dos projetos (1200x600) em `assets/covers/`. |
| `tools/og.py` | Gera a imagem de pré-visualização para redes sociais (`assets/og.png`). |
| `tools/add_covers.py`, `add_alerta_card.py`, `update_ifro.py`, `upgrade_site.py` | Scripts de edição do `index.html` (inserir capas e cartões, atualizar experiência, botões de currículo e links). |
| `assets/cv/` | Currículo em PDF, em português e em inglês. |

## 🖼 Telas

<p align="center"><img src="assets/covers/queimadas.png" alt="Capa do projeto de queimadas" width="70%"/></p>

## 🛠 Tecnologias

HTML, CSS e JavaScript puro (sem framework nem build), API de busca do GitHub, GitHub Pages. Scripts de apoio em Python (pandas, scikit-learn, matplotlib e Pillow para as imagens).

## ▶ Como rodar

Abra `index.html` no navegador, sem instalar nada. Para ver a demo de queimadas por um servidor local:

```bash
python -m http.server 8000
```

Depois acesse `http://localhost:8000/`. Para regenerar os dados da demo (precisa de `pandas` e `scikit-learn` e do CSV do repositório TCC-QUEIMADAS):

```bash
python tools/queimadas/build_data.py caminho/para/dados_modelagem_pvh.csv
```

## 📂 Estrutura

```text
gabcrrstt.github.io/
├── index.html           # site bilíngue PT/EN
├── queimadas/           # demo de queimadas (index.html + data.json)
├── assets/
│   ├── covers/          # capas dos projetos
│   ├── cv/              # currículos em PDF
│   └── og.png           # imagem de compartilhamento
└── tools/               # geradores de capas e de dados
```

## 👩‍💻 Autora

Feito por **Gabrielly Cristine** · [portfólio](https://gabcrrstt.github.io/) · [GitHub](https://github.com/gabcrrstt)
