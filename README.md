# marceloasl99.github.io

Página pessoal e portfólio de **Marcelo Lopes** — tech lover com 30+ anos em TI,
especializado em automação industrial, redes IT/OT e IA generativa.

**Site:** https://marceloasl99.github.io/

---

## Estrutura do repositório

| Arquivo | Função |
|---|---|
| `index.html` | Site completo (HTML + CSS + JS em arquivo único, sem build) |
| `sitemap.xml` | Sitemap para Google/Bing (home + subpáginas de demos no github.io) |
| `robots.txt` | Libera crawling e aponta para o sitemap |
| `.nojekyll` | Desativa o Jekyll do GitHub Pages (arquivos `_` e `.html` servidos direto) |
| `google326007ea2e30812d.html` | Arquivo de verificação do Google Search Console |
| `BingSiteAuth.xml` | Arquivo de verificação do Bing Webmaster Tools |

## Funcionalidades do site

- **Dois idiomas**: inglês (padrão) e português — botão `PT`/`EN` na navbar.
  A escolha fica salva em `localStorage` (chave `lang`).
  - Textos traduzidos usam atributos `data-en` / `data-pt` (elementos com conteúdo
    bilíngue) e `data-i18n="chave"` (strings do dicionário `I18N` no `<script>`).
  - Ao adicionar textos novos, seguir um desses dois padrões.
- **Dois temas**: claro e escuro — botão ☀/☾ na navbar.
  - Sem preferência salva, detecta `prefers-color-scheme` do sistema.
  - Variáveis CSS em `:root` (escuro) e `[data-theme="light"]` (claro).
  - Escolha salva em `localStorage` (chave `theme`).
- **Cards de projetos clicáveis**: o card inteiro leva ao repositório
  (stretched-link no título + handler de clique/Enter). No hover aparece um
  painel `.more` com tópicos do repo e datas de criação/atualização.
- **Animações**: orbes de luz flutuantes, gradiente animado no nome,
  marquee infinito de tecnologias, count-up nas estatísticas,
  reveal on scroll (IntersectionObserver), spotlight que segue o mouse
  nos cards e barra de progresso de scroll.
- **Responsivo** e respeita `prefers-reduced-motion`.

## Seções de projetos

Os cards são agrupados por categoria (categorização feita manualmente/por
keywords na geração):

| Seção | Critério |
|---|---|
| `#ot` — IT/OT, Networks & Infrastructure | Cisco, FortiGate, Modbus, SCADA, port scanners, PowerShell de redes |
| `#ai` — AI & Generative AI | LLM, RAG, n8n, OCR, agentes, GenAI |
| `#apps` — Web Apps & Tools | Demais projetos web/utilitários |
| `#cursos` — Audio Language Courses | Cursos de inglês e espanhol (`*-aulas-para-it`) |

**Excluídos propositalmente**: repositórios `dio-*`, `deteccao-anomalias-transacoes`
(projeto de curso DIO), `marceloasl99` (profile README) e o próprio
`marceloasl99.github.io`.

## Manutenção

### Adicionar/atualizar projetos

1. Buscar dados atualizados:
   ```bash
   curl -s "https://api.github.com/users/marceloasl99/repos?per_page=100" -o all.json
   ```
2. O `index.html` é estático — editar os cards manualmente na seção
   correspondente dentro de `<div class="grid">`, seguindo o padrão:

   ```html
   <article class="card" data-href="URL_DO_REPO" tabindex="0" role="link">
     <div class="card-top"><h3><a href="URL_DO_REPO">nome</a></h3>
       <div class="badges">
         <a class="live" href="HOMEPAGE" target="_blank" rel="noopener">demo ↗</a>
       </div></div>
     <p>descrição</p>
     <footer><span class="lang"><i style="background:COR"></i>Linguagem</span>
       <span class="stars">★ N</span></footer>
     <div class="more"><div class="more-row"><span class="topic">topico</span></div>
       <div class="more-meta">Created YYYY-MM-DD · Updated YYYY-MM-DD</div></div>
   </article>
   ```

   - Badge `demo ↗` só quando o repo tem GitHub Pages/demo próprio.
   - Badge `fork` (`<span class="tag fork">fork</span>`) para forks.
   - Cores de linguagem em `LANG_COLORS` (mapa no gerador) — referência:
     Python `#3572A5`, JS `#f1e05a`, TS `#3178c6`, HTML `#e34c26`,
     PowerShell `#012456`, PHP `#4F5D95`, Kotlin `#A97BFF`,
     Jupyter `#DA5B0B`, C# `#178600`.
   - Atualizar o contador `<span class="count">` da seção e as estatísticas
     do hero (`data-count` em projects/stars/AI projects).

3. Se houver novas subpáginas `*.github.io/<projeto>/`, adicionar ao
   `sitemap.xml`.

### Deploy

GitHub Pages serve direto do branch `main` na raiz — basta commit + push:

```bash
git add -A && git commit -m "..." && git push
```

Deploy leva ~1 minuto. Verificar com:

```bash
curl -s -o /dev/null -w "%{http_code}" https://marceloasl99.github.io/
```

## SEO e verificação

- **Google Search Console**: verificado via meta tag
  `google-site-verification` no `<head>` (2 tokens) + arquivo
  `google326007ea2e30812d.html`. Propriedade:
  `https://marceloasl99.github.io/` (prefixo de URL).
  - Sitemap enviado: `https://marceloasl99.github.io/sitemap.xml`
  - Indexação da home solicitada via Inspeção de URL.
- **Bing Webmaster Tools**: verificado via meta tag `msvalidate.01`
  e `BingSiteAuth.xml`. Enviar o mesmo sitemap em Sitemaps.
- Meta/OG tags em inglês no `<head>`; `og:locale=en_US`.
- `robots.txt` libera tudo e aponta o sitemap.

## Notas

- Site 100% estático — sem frameworks, sem build, sem dependências.
  Funciona offline exceto fontes do Google Fonts e avatar do GitHub.
- Contato: github.com/marceloasl99 · linkedin.com/in/marcelo-as-lopes
- Localização exibida no footer: São Paulo, SP — Brasil · Naturalidade: Brasil/Itália.
