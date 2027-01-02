# -*- coding: utf-8 -*-
"""Inject data-en/data-pt translations into project card descriptions."""
import re, html, json

T = {
"cisco-c9200-ot-investigation-collector": (
"Fast, read-only PowerShell collector for Cisco Catalyst 9200 OT network investigations covering health, logs, interfaces, VLANs, and traffic.",
"Coletor PowerShell rápido e somente leitura para investigações de rede OT em Cisco Catalyst 9200: saúde, logs, interfaces, VLANs e tráfego."),
"linux-homelab-dashboard": (
"Lightweight, zero-database server monitoring portal for Ubuntu, LXD containers, and Docker with real-time metrics, service catalog, and weather.",
"Portal leve de monitoramento de servidores sem banco de dados para Ubuntu, containers LXD e Docker, com métricas em tempo real, catálogo de serviços e clima."),
"Modbus-TCP-Server-Monitor": (
"Windows PowerShell Modbus TCP server GUI with real-time traffic monitoring, active-client statistics, RX/TX packet counters, and session logs.",
"Servidor GUI Modbus TCP em PowerShell para Windows com monitoramento de tráfego em tempo real, estatísticas de clientes ativos, contadores de pacotes RX/TX e logs de sessão."),
"ot-network-discovery": (
"Lightweight PowerShell utility for authorized IPv4 neighbor discovery and OT network inventory on Windows.",
"Utilitário PowerShell leve para descoberta autorizada de vizinhos IPv4 e inventário de rede OT no Windows."),
"php-port-scanner": (
"Lightweight, dependency-free TCP port scanner written in pure PHP for custom port ranges and service reachability testing.",
"Scanner de portas TCP leve e sem dependências em PHP puro, para faixas de portas personalizadas e testes de alcance de serviços."),
"php-web-port-scanner": (
"Browser-based TCP port scanner built with PHP, offering a clean web interface to test remote host connectivity and open services.",
"Scanner de portas TCP via navegador feito em PHP, com interface web limpa para testar conectividade de hosts remotos e serviços abertos."),
"portscanner": (
"Dual-mode network scanner: interactive web-based PHP remote port scanner and local PowerShell network, ports, firewall & traffic inspector.",
"Scanner de rede de modo duplo: scanner de portas remoto via PHP no navegador e inspetor local de rede, portas, firewall e tráfego em PowerShell."),
"scan-it-ot-network": (
"Read-only PowerShell toolkit for Cisco switch & FortiGate inventory across IT/OT industrial networks. Generates consolidated TXT reports and an interactive offline bilingual 2D topology map (HTML) — no installs, Microsoft binaries only, Copilot-ready JSON for 3D refinement.",
"Toolkit PowerShell somente leitura para inventário de switches Cisco e FortiGate em redes industriais IT/OT. Gera relatórios TXT consolidados e um mapa de topologia 2D interativo e offline bilíngue (HTML) — sem instalações, apenas binários Microsoft, JSON pronto para Copilot para refinamento 3D."),
"windows-full-system-report": (
"Comprehensive PowerShell 5.1+ audit tool generating deep hardware, OS, networking, security, and diagnostic inventory reports.",
"Ferramenta de auditoria completa em PowerShell 5.1+ que gera relatórios profundos de inventário de hardware, SO, rede, segurança e diagnóstico."),
"scada-v6": (
"Fork of Rapid SCADA v6: open-source industrial automation platform and core for supervisory control, telemetry, and IIoT systems.",
"Fork do Rapid SCADA v6: plataforma open source de automação industrial e base para supervisão, telemetria e sistemas IIoT."),
"painel-salas-sinalizacao": (
"Digital modernization of signaling panels for the 4 rooms",
"Modernização Digital de Painéis e Sinalização das 4 Salas"),
"industrial-toolkit": (
"Offline-first suite of 52 practical converters, calculators, and diagnostic tools for IT, OT, IoT, cybersecurity, and Industry 4.0.",
"Suíte offline-first com 52 conversores, calculadoras e ferramentas de diagnóstico para TI, OT, IoT, cibersegurança e Indústria 4.0."),
"universal-toolkit": (
"Comprehensive browser-based toolkit with 80+ offline tools across text, cryptography, finance, math, chemistry, networking, and Industry 4.0.",
"Toolkit completo via navegador com mais de 80 ferramentas offline de texto, criptografia, finanças, matemática, química, redes e Indústria 4.0."),
"universal-toolkit-2": (
"Searchable browser-based engineering suite with 90+ offline utilities covering conversion, math, finance, IT/OT, and cybersecurity.",
"Suíte de engenharia via navegador com busca e mais de 90 utilitários offline de conversão, matemática, finanças, TI/OT e cibersegurança."),
"agy-cli-toolbar": (
"Adaptive 2-line status bar for Google Antigravity CLI (agy) in pure Python. Tracks live API costs ($), context caching, 20-block quota bars & token speed.",
"Barra de status adaptativa de 2 linhas para o Google Antigravity CLI (agy) em Python puro. Acompanha custos de API em tempo real ($), cache de contexto, barras de cota de 20 blocos e velocidade de tokens."),
"antigravity-api-dashboard": (
"OpenAI-compliant API gateway and web dashboard for Google Antigravity CLI (agy) with warm process pooling, multi-account round-robin, and Gemini 3.8 Flash.",
"Gateway de API compatível com OpenAI e dashboard web para o Google Antigravity CLI (agy) com pool de processos aquecidos, round-robin multi-conta e Gemini 3.8 Flash."),
"canonical-rag": (
"Ultra-lightweight (~40MB RAM), Zero-GPU Two-Stage RAG engine powered by SQLite FTS5, local FlashRank cross-encoder, and semantic caching.",
"Motor RAG ultraleve (~40MB RAM), sem GPU, em duas etapas, com SQLite FTS5, cross-encoder FlashRank local e cache semântico."),
"local-doc-consolidator": (
"100% offline local enterprise document consolidator & multi-format OCR indexer (PDF, Word, Excel, PPTX, Images) designed for Microsoft 365 Copilot.",
"Consolidador local 100% offline de documentos corporativos e indexador OCR multi-formato (PDF, Word, Excel, PPTX, imagens) feito para o Microsoft 365 Copilot."),
"local-llm": (
"Cross-platform terminal launcher (Windows, Linux & macOS) for local GGUF LLMs with llama.cpp — responsive TUI with 8 themes, / autocomplete, auto CPU/Metal/Vulkan/CUDA tuning, Web UI, Local API & 5-prompt model benchmark.",
"Launcher de terminal multiplataforma (Windows, Linux e macOS) para LLMs locais GGUF com llama.cpp — TUI responsiva com 8 temas, autocompletar /, ajuste automático de CPU/Metal/Vulkan/CUDA, Web UI, API local e benchmark de 5 prompts."),
"n8n-workflow-atendimento": (
"Telegram support bot built with n8n generated by code: RAG over a knowledge base, guided support, protocols, queue and Data Tables. Learning project with 100% fictional data (MatriX Celular operator).",
"Bot de atendimento no Telegram com n8n gerado por código: RAG sobre base de conhecimento, suporte guiado, protocolos, fila e Data Tables. Projeto de aprendizado com dados 100% fictícios (operadora MatriX Celular)."),
"Game-Respawn-Tracker": (
"Modern web application to manage boss, loot chest, and event respawn timers for online MMORPGs with real-time countdowns and logs.",
"Aplicação web moderna para gerenciar temporizadores de respawn de chefes, baús de loot e eventos de MMORPGs online, com contagem regressiva em tempo real e logs."),
"spawn-chrono": (
"Universal single-screen MMORPG respawn HUD and boss kill tracker with high-precision cooldown timers, synthesized Web Audio chimes, and zero scroll.",
"HUD universal de respawn de MMORPG em tela única e rastreador de abates de chefes com timers de cooldown de alta precisão, sinos sintetizados via Web Audio e rolagem zero."),
"football-manager": (
"Tactical football management simulation game with squad management, match simulation engine, player transfers, and league championship tables.",
"Simulação tática de gestão de futebol com gerenciamento de elenco, motor de simulação de partidas, transferências de jogadores e tabelas de campeonato."),
"football-manager-en": (
"A fast, deep, retro-modern European football management simulation running entirely in the browser with PWA support: England, Spain, Germany, Italy, and UEFA Champions League.",
"Simulação de gestão de futebol europeu rápida, profunda e retrô-modernista rodando inteiramente no navegador com suporte a PWA: Inglaterra, Espanha, Alemanha, Itália e UEFA Champions League."),
"arcade-retro-web": (
"Authentic collection of 12 classic retro arcade games with CRT cabinet aesthetics, Web Audio API sound synthesis, and mobile touch controls.",
"Coleção autêntica de 12 jogos clássicos de fliperama retrô com estética de gabinete CRT, síntese de som via Web Audio API e controles touch para mobile."),
"blackjack": (
"Classic casino Blackjack game with responsive interface, virtual bankroll management, and dual local/shared PHP file-based leaderboard.",
"Jogo clássico de Blackjack de cassino com interface responsiva, gerenciamento de banca virtual e placar local/compartilhado via arquivo PHP."),
"mega-sena": (
"Statistical analysis, simulator and lottery planner for Mega-Sena — standalone web app + Streamlit dashboard + Python pipeline with official CAIXA data",
"Análise estatística, simulador e planejador de bolões para a Mega-Sena — app web standalone + dashboard Streamlit + pipeline Python com dados oficiais CAIXA"),
"brasileirao-rebaixamento-2026": (
"Brasileirão 2026 relegation simulator with calibrated stochastic model, Monte Carlo simulation and interactive prediction interface.",
"Simulador de Rebaixamento do Brasileirão 2026 com modelo estocástico calibrado, simulação Monte Carlo e interface interativa de palpites."),
"sorteio": (
"Lightweight and customizable random raffle, sweepstakes, and lucky draw application with animated results and duplicate prevention.",
"Aplicativo leve e personalizável de sorteios, rifas e draws com resultados animados e prevenção de duplicatas."),
"astro-history": (
"Empirical, reproducible statistical research platform analyzing historical events against astronomical and planetary alignment datasets.",
"Plataforma de pesquisa estatística empírica e reproduzível que analisa eventos históricos contra conjuntos de dados de alinhamentos astronômicos e planetários."),
"bible-code": (
"Reproducible statistical analysis and Equidistant Letter Sequence (ELS) search engine across the Hebrew Torah with IID, Block, and Markov null models.",
"Análise estatística reproduzível e motor de busca Equidistant Letter Sequence (ELS) na Torá hebraica com modelos nulos IID, Block e Markov."),
"calculator": (
"High-precision scientific web calculator with function plotter, finance lab, CIDR subnet calculator, physical constants, and 10 custom themes.",
"Calculadora científica web de alta precisão com plotter de funções, laboratório financeiro, calculadora de sub-redes CIDR, constantes físicas e 10 temas personalizados."),
"cyber-bbs": (
"Retro 1990s BBS simulator for the modern web with ANSI terminal, live news, weather, GitHub, Netmail, games, files, and offline-first data.",
"Simulador retrô de BBS dos anos 1990 para a web moderna, com terminal ANSI, notícias ao vivo, clima, GitHub, Netmail, jogos, arquivos e dados offline-first."),
"dashboard-financeiro": (
"Personal finance control system running on Ubuntu/nginx: multi-account tracking, credit cards, recurring expenses, cash flow, and statement import.",
"Sistema de controle de finanças pessoais rodando em Ubuntu/nginx: controle multi-contas, cartões de crédito, despesas recorrentes, fluxo de caixa e importação de extratos."),
"PsiqueOS": (
"Management system for psychoanalysis clinics: schedule, patients, AI-powered medical records, treatment plans, finance and tax (receipts/NFS-e). Django + Docker, VPN access.",
"Gestão para consultório de psicanálise: agenda, pacientes, prontuário com IA, planos de tratamento, financeiro e fiscal (recibos/NFS-e). Django + Docker, acesso via VPN."),
"radar-imoveis": (
"Real estate data pipeline and opportunity scoring engine for scraping, cleaning, deduplicating, and analyzing property listings in São Paulo.",
"Pipeline de dados imobiliários e motor de pontuação de oportunidades para coleta, limpeza, deduplicação e análise de anúncios de imóveis em São Paulo."),
"universal-text-converter": (
"Modern browser-based text conversion suite with glassmorphism UI: binary, hex, Base64, cryptographic hashing, and developer utilities.",
"Suíte moderna de conversão de texto via navegador com UI glassmorphism: binário, hex, Base64, hash criptográfico e utilitários para desenvolvedores."),
"wearos-gym-app": (
"Gym Control — a watch app designed to work standalone, no phone needed. Tap START WORKOUT, do your sets and the watch counts reps from arm movement. Between sets, it shows rest time.",
"Gym Control — um app para o relógio, pensado para funcionar sozinho, sem celular. Você toca em INICIAR TREINO, faz as séries e o relógio conta as repetições pelo movimento do braço. Entre as séries, ele mostra o tempo de descanso."),
"AcupunctureOS": (
"Management system for acupuncture clinics: schedule, patients, AI-powered medical records, treatment plans, finance, tax (receipts/NFS-e). Django + Docker, VPN access.",
"Gestão para consultório de acupuntura: agenda, pacientes, prontuário com IA, planos de tratamento, financeiro, fiscal (recibos/NFS-e). Django + Docker, acesso via VPN."),
"espanhol-aulas-para-it": (
"Open Spanish audio course for Brazilian IT/OT professionals (120 lessons, ~35h). Focus on Argentine Spanish (80%) and Spain Spanish (20%), with responsive web player and voices generated by Qwen3-TTS and Kokoro on Kaggle.",
"Curso aberto de espanhol em áudio para brasileiros de IT/OT (120 aulas, ~35h). Foco em espanhol da Argentina (80%) e Espanha (20%), com player web responsivo e vozes geradas por Qwen3-TTS e Kokoro no Kaggle."),
"ingles-aulas-para-it": (
"Open advanced English audio course (B2+/C1-C2) for Brazilian IT/OT, AI and leadership professionals (100 lessons, ~29h). Focus on American English (80%) and British English (20%), with responsive web player and voices generated by Qwen3-TTS and Kokoro on Kaggle.",
"Curso aberto de inglês avançado (B2+/C1-C2) em áudio para brasileiros de IT/OT, IA e liderança (100 aulas, ~29h). Foco em inglês americano (80%) e britânico (20%), com player web responsivo e vozes geradas por Qwen3-TTS e Kokoro no Kaggle."),
"ot-cybersecurity-audio-course": (
"Free, introductory audio course on OT and ICS cybersecurity in US English (50 lessons, ~16h). Covers IEC 62443, ISA/IEC 62443 zones and conduits, NIST SP 800-82 and industrial network defense, with full scripts and one-page summaries.",
"Curso aberto e introdutório de cibersegurança OT/ICS em inglês americano (50 aulas, ~16h). Cobre IEC 62443, zonas e conduítes ISA/IEC 62443, NIST SP 800-82 e defesa de redes industriais, com roteiros completos e resumos de uma página."),
"ai-agents-audio-course": (
"Open audio course on AI, LLMs and agents in US English for IT, networking and OT engineers (53 lessons, ~18h). Covers local LLMs, RAG, MCP, AI governance and the EU AI Act, with one-page summaries, a responsive web player and Qwen3-TTS narration.",
"Curso aberto de IA, LLMs e agentes em inglês americano para engenheiros de TI, redes e OT (53 aulas, ~18h). Cobre LLMs locais, RAG, MCP, governança de IA e o EU AI Act, com resumos de uma página, player web responsivo e narração Qwen3-TTS."),
"microsoft-entra-id-sso-guide": (
"Bilingual (PT/EN) step-by-step guide to Microsoft Entra ID SSO for third-party software — SAML 2.0, OIDC, SCIM, conditional access, an interactive flow simulator, and a Cenosco IMS case study.",
"Guia bilíngue (PT/EN) passo a passo de SSO com Microsoft Entra ID em softwares de terceiros — SAML 2.0, OIDC, SCIM, acesso condicional, simulador interativo de fluxo e estudo de caso Cenosco IMS."),
}

src = open('index.html', encoding='utf-8').read()
count = 0
missing = []

def fix_card(m):
    global count
    card = m.group(0)
    name = re.search(r'github\.com/marceloasl99/([A-Za-z0-9_.-]+)"', card)
    if not name:
        return card
    repo = name.group(1)
    if repo not in T:
        missing.append(repo)
        return card
    en, pt = T[repo]
    en_e = html.escape(en, quote=True)
    pt_e = html.escape(pt, quote=True)
    en_inner = html.escape(en)
    new_p = f'<p data-en="{en_e}" data-pt="{pt_e}">{en_inner}</p>'
    new_card, n = re.subn(r'<p>.*?</p>', new_p, card, count=1, flags=re.S)
    if n:
        count += 1
        return new_card
    return card

out = re.sub(r'<article class="card".*?</article>', fix_card, src, flags=re.S)
open('index.html', 'w', encoding='utf-8').write(out)
print('updated:', count)
print('missing:', missing)
