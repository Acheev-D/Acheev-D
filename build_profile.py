#!/usr/bin/env python3
import html
import json
import os
import subprocess
from datetime import datetime, timezone

USERNAME = os.environ.get("GITHUB_REPOSITORY_OWNER", "Acheev-D")
OUT_ASSETS = os.environ.get("ASSETS_DIR", "assets")
SVG_NS = "http://" + "www.w3.org/2000/svg"

FONT_SANS = "'SF Pro Display', 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif"
FONT_MONO = "'SF Mono', 'Fira Code', 'JetBrains Mono', ui-monospace, Menlo, Consolas, monospace"

LANG_COLORS = {
    "TypeScript": "#38BDF8",
    "Python": "#818CF8",
    "JavaScript": "#FBBF24",
    "HTML": "#F472B6",
    "CSS": "#34D399",
    "WebAssembly": "#A78BFA",
}


def gh_api(endpoint):
    out = subprocess.check_output(["gh", "api", endpoint], text=True)
    return json.loads(out)


def fetch_metrics():
    user = gh_api(f"users/{USERNAME}")
    repos = gh_api(f"users/{USERNAME}/repos?per_page=100&sort=pushed")

    public_repos = user.get("public_repos", len(repos))
    followers = user.get("followers", 0)
    total_stars = sum(r.get("stargazers_count", 0) for r in repos)

    lang_counts = {}
    for r in repos:
        if r.get("name") == USERNAME:
            continue
        lang = r.get("language")
        if lang:
            lang_counts[lang] = lang_counts.get(lang, 0) + 1

    non_profile = [r for r in repos if r.get("name") != USERNAME]
    latest_repo = non_profile[0].get("name", "offer-lens") if non_profile else "offer-lens"
    if len(latest_repo) > 18:
        latest_repo = latest_repo[:17] + "…"

    total_lang = sum(lang_counts.values()) or 1
    top_langs = sorted(lang_counts.items(), key=lambda kv: kv[1], reverse=True)[:4]
    lang_shares = [(k, round(v * 100 / total_lang)) for k, v in top_langs]

    return {
        "public_repos": public_repos,
        "total_stars": total_stars,
        "followers": followers,
        "latest_repo": latest_repo,
        "lang_shares": lang_shares or [("Python", 40), ("TypeScript", 35), ("JavaScript", 25)],
        "updated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
    }


def write_svg(name, content):
    os.makedirs(OUT_ASSETS, exist_ok=True)
    with open(os.path.join(OUT_ASSETS, name), "w", encoding="utf-8") as f:
        f.write(content)


def build_hero():
    svg = f'''<svg xmlns="{SVG_NS}" viewBox="0 0 1200 380" width="100%" role="img" aria-label="Acheev - AI and Systems Builder">
  <defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#050814"/>
      <stop offset="50%" stop-color="#0A1024"/>
      <stop offset="100%" stop-color="#070C1A"/>
    </linearGradient>
    <linearGradient id="accentGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38BDF8"/>
      <stop offset="50%" stop-color="#818CF8"/>
      <stop offset="100%" stop-color="#34D399"/>
    </linearGradient>
    <linearGradient id="cardStroke" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.45"/>
      <stop offset="50%" stop-color="#818CF8" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#34D399" stop-opacity="0.35"/>
    </linearGradient>
    <radialGradient id="aurora1" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#38BDF8" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="aurora2" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#818CF8" stop-opacity="0.24"/>
      <stop offset="100%" stop-color="#818CF8" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="aurora3" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#34D399" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#34D399" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid" width="36" height="36" patternUnits="userSpaceOnUse">
      <path d="M 36 0 L 0 0 0 36" fill="none" stroke="#94A3B8" stroke-opacity="0.06" stroke-width="1"/>
      <circle cx="0" cy="0" r="1.1" fill="#38BDF8" fill-opacity="0.18"/>
    </pattern>
    <filter id="glow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="4" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="heroClip"><rect x="0" y="0" width="1200" height="380" rx="22"/></clipPath>
  </defs>
  <style>
    .title {{ font-family: {FONT_SANS}; font-weight: 800; letter-spacing: -1.5px; }}
    .subtitle {{ font-family: {FONT_SANS}; font-weight: 400; }}
    .mono {{ font-family: {FONT_MONO}; }}
    .pulse {{ animation: pulseAnim 2.4s ease-in-out infinite; }}
    .orbitSlow {{ animation: spinCW 28s linear infinite; transform-origin: 950px 190px; }}
    .orbitRev {{ animation: spinCCW 19s linear infinite; transform-origin: 950px 190px; }}
    .waveDraw {{ stroke-dasharray: 420; stroke-dashoffset: 420; animation: drawWave 4.5s ease-in-out infinite; }}
    .scanLine {{ animation: scanMove 6.5s ease-in-out infinite; }}
    .float1 {{ animation: floatY 5.5s ease-in-out infinite; }}
    .float2 {{ animation: floatY 7s ease-in-out infinite 1.2s; }}
    .cursor {{ animation: blink 1.1s steps(2, start) infinite; }}
    @keyframes pulseAnim {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
    @keyframes spinCW {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
    @keyframes spinCCW {{ from {{ transform: rotate(360deg); }} to {{ transform: rotate(0deg); }} }}
    @keyframes drawWave {{
      0% {{ stroke-dashoffset: 420; opacity: 0.35; }}
      45% {{ stroke-dashoffset: 0; opacity: 1; }}
      85% {{ stroke-dashoffset: 0; opacity: 1; }}
      100% {{ stroke-dashoffset: -420; opacity: 0.35; }}
    }}
    @keyframes scanMove {{
      0% {{ transform: translateX(-220px); opacity: 0; }}
      20% {{ opacity: 0.45; }}
      80% {{ opacity: 0.45; }}
      100% {{ transform: translateX(1320px); opacity: 0; }}
    }}
    @keyframes floatY {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-8px); }} }}
    @keyframes blink {{ to {{ visibility: hidden; }} }}
  </style>
  <g clip-path="url(#heroClip)">
    <rect width="1200" height="380" fill="url(#bgGrad)"/>
    <rect width="1200" height="380" fill="url(#grid)"/>
    <circle cx="240" cy="70" r="240" fill="url(#aurora1)">
      <animate attributeName="cx" values="240;320;240" dur="14s" repeatCount="indefinite"/>
      <animate attributeName="cy" values="70;115;70" dur="11s" repeatCount="indefinite"/>
    </circle>
    <circle cx="960" cy="210" r="260" fill="url(#aurora2)">
      <animate attributeName="cx" values="960;900;960" dur="16s" repeatCount="indefinite"/>
      <animate attributeName="cy" values="210;160;210" dur="13s" repeatCount="indefinite"/>
    </circle>
    <circle cx="640" cy="340" r="210" fill="url(#aurora3)">
      <animate attributeName="cx" values="640;710;640" dur="15s" repeatCount="indefinite"/>
    </circle>
    <rect class="scanLine" x="0" y="0" width="140" height="380" fill="url(#aurora1)" opacity="0.18"/>
    <g transform="translate(56, 48)">
      <rect x="0" y="0" width="298" height="30" rx="15" fill="#0F172A" fill-opacity="0.85" stroke="#38BDF8" stroke-opacity="0.3"/>
      <circle cx="18" cy="15" r="4.5" fill="#34D399" filter="url(#glow)" class="pulse"/>
      <text x="32" y="19" fill="#E2E8F0" font-size="11.5" class="mono" letter-spacing="1.2">ONLINE // CSE CORE · 2025–2029</text>
    </g>
    <text x="56" y="152" fill="#F8FAFC" font-size="66" class="title">ACHEEV</text>
    <rect x="58" y="168" width="160" height="4" rx="2" fill="url(#accentGrad)"/>
    <text x="58" y="206" fill="#CBD5E1" font-size="19.5" class="subtitle">
      Building <tspan fill="#38BDF8" font-weight="600">AI agents</tspan>, <tspan fill="#818CF8" font-weight="600">WebAssembly micro-engines</tspan>, and real-time systems
    </text>
    <text x="58" y="234" fill="#94A3B8" font-size="16" class="subtitle">
      driven by one goal: advancing technology so it genuinely improves people&#39;s lives.
    </text>
    <g transform="translate(56, 268)">
      <rect x="0" y="0" width="248" height="42" rx="12" fill="#0D1528" fill-opacity="0.9" stroke="#38BDF8" stroke-opacity="0.28"/>
      <text x="16" y="17" fill="#64748B" font-size="9.5" class="mono" letter-spacing="1.4">BASE LOCATION</text>
      <text x="16" y="33" fill="#E2E8F0" font-size="13" class="mono" font-weight="600">Find if you can!</text>
      <rect x="266" y="0" width="248" height="42" rx="12" fill="#0D1528" fill-opacity="0.9" stroke="#34D399" stroke-opacity="0.32"/>
      <text x="282" y="17" fill="#64748B" font-size="9.5" class="mono" letter-spacing="1.4">STATUS LOG</text>
      <text x="282" y="33" fill="#34D399" font-size="13" class="mono" font-weight="600">&gt; Fact: I am trying.<tspan class="cursor">_</tspan></text>
    </g>
    <g>
      <circle cx="950" cy="190" r="126" fill="none" stroke="#38BDF8" stroke-opacity="0.22" stroke-width="1.2" stroke-dasharray="6 8" class="orbitSlow"/>
      <circle cx="950" cy="190" r="92" fill="none" stroke="#818CF8" stroke-opacity="0.32" stroke-width="1.4" stroke-dasharray="26 14 4 14" class="orbitRev"/>
      <circle cx="950" cy="190" r="54" fill="#0B1224" fill-opacity="0.85" stroke="url(#accentGrad)" stroke-width="1.6"/>
      <line x1="855" y1="118" x2="950" y2="190" stroke="#38BDF8" stroke-opacity="0.25" stroke-width="1"/>
      <line x1="1058" y1="126" x2="950" y2="190" stroke="#818CF8" stroke-opacity="0.25" stroke-width="1"/>
      <line x1="1044" y1="274" x2="950" y2="190" stroke="#34D399" stroke-opacity="0.25" stroke-width="1"/>
      <line x1="846" y1="262" x2="950" y2="190" stroke="#38BDF8" stroke-opacity="0.25" stroke-width="1"/>
      <path id="orbitPath" d="M 950 64 A 126 126 0 1 1 949.9 64" fill="none"/>
      <circle r="4.5" fill="#38BDF8" filter="url(#glow)"><animateMotion dur="7s" repeatCount="indefinite"><mpath href="#orbitPath"/></animateMotion></circle>
      <circle r="3.5" fill="#34D399" filter="url(#glow)"><animateMotion dur="7s" begin="3.5s" repeatCount="indefinite"><mpath href="#orbitPath"/></animateMotion></circle>
      <path d="M 806 190 C 836 125, 864 255, 894 190 C 920 140, 944 238, 972 190 C 996 156, 1020 220, 1046 190 C 1064 174, 1080 202, 1098 190"
            fill="none" stroke="url(#accentGrad)" stroke-width="2.6" stroke-linecap="round" filter="url(#glow)" class="waveDraw"/>
      <text x="950" y="186" text-anchor="middle" fill="#F8FAFC" font-size="13" class="mono" font-weight="700" letter-spacing="1.5">WASM</text>
      <text x="950" y="203" text-anchor="middle" fill="#38BDF8" font-size="9.5" class="mono" letter-spacing="1.2">AI · RAG</text>
      <g class="float1">
        <rect x="786" y="76" width="118" height="28" rx="8" fill="#0F172A" fill-opacity="0.92" stroke="#38BDF8" stroke-opacity="0.4"/>
        <circle cx="800" cy="90" r="3" fill="#38BDF8"/>
        <text x="810" y="94" fill="#E2E8F0" font-size="10.5" class="mono">1-bit Vector</text>
      </g>
      <g class="float2">
        <rect x="1028" y="88" width="114" height="28" rx="8" fill="#0F172A" fill-opacity="0.92" stroke="#818CF8" stroke-opacity="0.4"/>
        <circle cx="1042" cy="102" r="3" fill="#818CF8"/>
        <text x="1052" y="106" fill="#E2E8F0" font-size="10.5" class="mono">95B Physics</text>
      </g>
      <g class="float1">
        <rect x="1014" y="276" width="128" height="28" rx="8" fill="#0F172A" fill-opacity="0.92" stroke="#34D399" stroke-opacity="0.4"/>
        <circle cx="1028" cy="290" r="3" fill="#34D399"/>
        <text x="1038" y="294" fill="#E2E8F0" font-size="10.5" class="mono">Multi-Agents</text>
      </g>
    </g>
    <rect x="1" y="1" width="1198" height="378" rx="21" fill="none" stroke="url(#cardStroke)" stroke-width="1.5"/>
  </g>
</svg>'''
    write_svg("hero.svg", svg)


def make_project_card(filename, title, tag, accent, accent2, desc1, desc2, stack_pills, graphic_svg):
    pills_svg = []
    px = 28
    for p in stack_pills:
        pw = max(56, len(p) * 7.4 + 20)
        pills_svg.append(
            f'<rect x="{px}" y="172" width="{pw:.0f}" height="24" rx="7" fill="#111C33" stroke="{accent}" stroke-opacity="0.28"/>'
            f'<text x="{px + pw/2:.1f}" y="188" text-anchor="middle" fill="#CBD5E1" font-size="10.5" class="mono">{p}</text>'
        )
        px += pw + 8
    pills_block = "\n    ".join(pills_svg)

    svg = f'''<svg xmlns="{SVG_NS}" viewBox="0 0 580 218" width="100%" role="img" aria-label="{title}">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#080D1A"/>
      <stop offset="100%" stop-color="#0E172B"/>
    </linearGradient>
    <linearGradient id="borderGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.55"/>
      <stop offset="60%" stop-color="{accent2}" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#1E293B" stop-opacity="0.5"/>
    </linearGradient>
    <radialGradient id="spot" cx="85%" cy="30%" r="55%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.2"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0"/>
    </radialGradient>
    <filter id="glow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="3" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="clip"><rect width="580" height="218" rx="18"/></clipPath>
  </defs>
  <style>
    .h {{ font-family: {FONT_SANS}; font-weight: 700; }}
    .p {{ font-family: {FONT_SANS}; font-weight: 400; }}
    .mono {{ font-family: {FONT_MONO}; }}
    .pulse {{ animation: pulse 2.2s ease-in-out infinite; }}
    @keyframes pulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
  </style>
  <g clip-path="url(#clip)">
    <rect width="580" height="218" fill="url(#bg)"/>
    <rect width="580" height="218" fill="url(#spot)"/>
    <rect x="28" y="24" width="{len(tag)*7.6 + 26:.0f}" height="24" rx="12" fill="{accent}" fill-opacity="0.12" stroke="{accent}" stroke-opacity="0.45"/>
    <circle cx="40" cy="36" r="3" fill="{accent}" class="pulse"/>
    <text x="50" y="40" fill="{accent}" font-size="10.5" class="mono" font-weight="600" letter-spacing="0.8">{tag}</text>
    <text x="28" y="84" fill="#F8FAFC" font-size="24" class="h">{title}</text>
    <text x="28" y="114" fill="#CBD5E1" font-size="13.5" class="p">{desc1}</text>
    <text x="28" y="134" fill="#94A3B8" font-size="13.5" class="p">{desc2}</text>
    {pills_block}
    <g transform="translate(388, 28)">
      <rect x="0" y="0" width="164" height="162" rx="14" fill="#060A14" fill-opacity="0.8" stroke="#334155" stroke-opacity="0.45"/>
      {graphic_svg}
    </g>
    <rect x="1" y="1" width="578" height="216" rx="17" fill="none" stroke="url(#borderGrad)" stroke-width="1.4"/>
  </g>
</svg>'''
    write_svg(filename, svg)


def build_cards():
    make_project_card(
        "card-wasm-vector.svg", "wasm-vector-lite", "1-BIT WASM RAG", "#38BDF8", "#818CF8",
        "Zero-dependency multi-threaded WebAssembly", "vector DB with 1-bit binary quantization.",
        ["WebAssembly", "JavaScript", "RAG"],
        '''<text x="16" y="26" fill="#64748B" font-size="9" class="mono">POPCNT // HAMMING</text>
      <text x="16" y="54" fill="#38BDF8" font-size="12" class="mono">10110010 0110<animate attributeName="opacity" values="0.3;1;0.3" dur="2.1s" repeatCount="indefinite"/></text>
      <text x="16" y="76" fill="#818CF8" font-size="12" class="mono">01001101 1001<animate attributeName="opacity" values="0.9;0.25;0.9" dur="2.6s" repeatCount="indefinite"/></text>
      <text x="16" y="98" fill="#34D399" font-size="12" class="mono">11010110 0011<animate attributeName="opacity" values="0.4;1;0.4" dur="1.8s" repeatCount="indefinite"/></text>
      <rect x="16" y="118" width="132" height="8" rx="4" fill="#1E293B"/>
      <rect x="16" y="118" width="42" height="8" rx="4" fill="#38BDF8" filter="url(#glow)"><animate attributeName="width" values="24;128;64;132;24" dur="4.2s" repeatCount="indefinite"/></rect>
      <text x="16" y="146" fill="#94A3B8" font-size="9.5" class="mono">60 FPS · WORKER RAM</text>'''
    )
    make_project_card(
        "card-kinetix.svg", "kinetix-ui", "95 BYTES GZIPPED", "#818CF8", "#C084FC",
        "Battery-safe WebAssembly spring physics", "engine compiled from a custom raw-hex DSL.",
        ["Wasm", "Physics", "Zero-Dep"],
        '''<text x="16" y="26" fill="#64748B" font-size="9" class="mono">FPU // SPRING LOOP</text>
      <line x1="16" y1="88" x2="148" y2="88" stroke="#334155" stroke-dasharray="3 4"/>
      <path id="springWave" d="M 16 88 C 30 34, 46 142, 62 88 C 76 50, 92 124, 108 88 C 120 68, 134 104, 148 88" fill="none" stroke="#818CF8" stroke-width="2.4" stroke-linecap="round"/>
      <circle r="5" fill="#C084FC" filter="url(#glow)"><animateMotion dur="3.2s" repeatCount="indefinite"><mpath href="#springWave"/></animateMotion></circle>
      <text x="16" y="146" fill="#94A3B8" font-size="9.5" class="mono">48B SHARED MEMORY</text>'''
    )
    make_project_card(
        "card-medfinder.svg", "MedFinder", "60S PHARMACY VERIFY", "#34D399", "#38BDF8",
        "Real-time last-mile medicine availability", "network connecting patients &amp; pharmacies.",
        ["TypeScript", "React", "Vite"],
        '''<text x="16" y="26" fill="#64748B" font-size="9" class="mono">LIVE RADAR // LOCAL</text>
      <circle cx="82" cy="88" r="14" fill="none" stroke="#34D399" stroke-width="1.6"><animate attributeName="r" values="10;46" dur="2.6s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.9;0" dur="2.6s" repeatCount="indefinite"/></circle>
      <circle cx="82" cy="88" r="14" fill="none" stroke="#38BDF8" stroke-width="1.4"><animate attributeName="r" values="10;46" dur="2.6s" begin="1.3s" repeatCount="indefinite"/><animate attributeName="opacity" values="0.8;0" dur="2.6s" begin="1.3s" repeatCount="indefinite"/></circle>
      <circle cx="82" cy="88" r="5.5" fill="#34D399" filter="url(#glow)"/>
      <circle cx="110" cy="70" r="3" fill="#F8FAFC"/>
      <circle cx="56" cy="102" r="3" fill="#38BDF8"/>
      <text x="16" y="146" fill="#94A3B8" font-size="9.5" class="mono">VERCEL · LIVE APP</text>'''
    )
    make_project_card(
        "card-offer-lens.svg", "offer-lens", "FOUNDER AI AGENT", "#FBBF24", "#F472B6",
        "AI agent helping founders decode investor", "term sheets with 2 human checkpoints.",
        ["TypeScript", "AI Agents", "Vercel"],
        '''<text x="16" y="26" fill="#64748B" font-size="9" class="mono">CHECKPOINT PIPELINE</text>
      <path id="pipe" d="M 32 86 L 132 86" stroke="#334155" stroke-width="2.5"/>
      <circle cx="32" cy="86" r="11" fill="#0F172A" stroke="#FBBF24" stroke-width="2"/>
      <circle cx="82" cy="86" r="11" fill="#0F172A" stroke="#F472B6" stroke-width="2"/>
      <circle cx="132" cy="86" r="11" fill="#0F172A" stroke="#34D399" stroke-width="2"/>
      <circle r="4.5" fill="#FBBF24" filter="url(#glow)"><animateMotion dur="2.8s" repeatCount="indefinite"><mpath href="#pipe"/></animateMotion></circle>
      <text x="32" y="114" text-anchor="middle" fill="#94A3B8" font-size="8.5" class="mono">SCAN</text>
      <text x="82" y="114" text-anchor="middle" fill="#94A3B8" font-size="8.5" class="mono">MATH</text>
      <text x="132" y="114" text-anchor="middle" fill="#34D399" font-size="8.5" class="mono">SIGN</text>
      <text x="16" y="146" fill="#94A3B8" font-size="9.5" class="mono">TEAM PRAVAK · 2026</text>'''
    )
    make_project_card(
        "card-gst-copilot.svg", "gst-copilot", "4-AGENT AUDIT", "#22D3EE", "#34D399",
        "GST ITC reconciliation copilot matching", "purchase registers vs GSTR-2B with failover.",
        ["Python", "Gemini", "Groq"],
        '''<text x="16" y="26" fill="#64748B" font-size="9" class="mono">GSTR-2B // SYNC</text>
      <rect x="20" y="48" width="124" height="12" rx="4" fill="#1E293B"/>
      <rect x="20" y="48" width="96" height="12" rx="4" fill="#22D3EE"><animate attributeName="width" values="55;124;96;55" dur="3.6s" repeatCount="indefinite"/></rect>
      <rect x="20" y="72" width="124" height="12" rx="4" fill="#1E293B"/>
      <rect x="20" y="72" width="112" height="12" rx="4" fill="#34D399"><animate attributeName="width" values="124;72;118;124" dur="3.6s" repeatCount="indefinite"/></rect>
      <rect x="20" y="96" width="124" height="12" rx="4" fill="#1E293B"/>
      <rect x="20" y="96" width="84" height="12" rx="4" fill="#818CF8"><animate attributeName="width" values="40;112;84;40" dur="3.6s" repeatCount="indefinite"/></rect>
      <text x="16" y="146" fill="#94A3B8" font-size="9.5" class="mono">DETERMINISTIC RULES</text>'''
    )
    make_project_card(
        "card-gridpulse.svg", "gridpulse-delhi", "PREDICTIVE GRID", "#A78BFA", "#38BDF8",
        "Delhi SLDC grid dispatch &amp; predictive load", "forecasting cockpit built for speed.",
        ["Python", "LightGBM", "DuckDB"],
        '''<text x="16" y="26" fill="#64748B" font-size="9" class="mono">MW LOAD FORECAST</text>
      <polyline points="18,116 42,98 66,104 90,62 114,76 146,48" fill="none" stroke="#A78BFA" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="220" stroke-dashoffset="0">
        <animate attributeName="stroke-dashoffset" values="220;0;0" dur="3.5s" repeatCount="indefinite"/>
      </polyline>
      <circle cx="90" cy="62" r="4" fill="#38BDF8" filter="url(#glow)" class="pulse"/>
      <circle cx="146" cy="48" r="4" fill="#A78BFA" filter="url(#glow)" class="pulse"/>
      <text x="16" y="146" fill="#94A3B8" font-size="9.5" class="mono">POLARS · STREAMLIT</text>'''
    )


def build_telemetry(m):
    bar_x, bar_w, cur_x = 40, 1120, 40
    segments, legend = [], []
    total_pct = sum(p for _, p in m["lang_shares"]) or 100
    for idx, (lang, pct) in enumerate(m["lang_shares"]):
        w = max(40, int(bar_w * (pct / total_pct)))
        if idx == len(m["lang_shares"]) - 1:
            w = max(20, (bar_x + bar_w) - cur_x)
        color = LANG_COLORS.get(lang, "#94A3B8")
        segments.append(f'<rect x="{cur_x}" y="156" width="{w - 4}" height="10" rx="5" fill="{color}" opacity="0.92"/>')
        lx = 40 + idx * 195
        safe_lang = html.escape(str(lang), quote=True)
        legend.append(f'<circle cx="{lx + 6}" cy="188" r="4.5" fill="{color}"/><text x="{lx + 18}" y="192" fill="#CBD5E1" font-size="12" class="mono">{safe_lang} {pct}%</text>')
        cur_x += w
    safe_repo = html.escape(str(m["latest_repo"]), quote=True)

    svg = f'''<svg xmlns="{SVG_NS}" viewBox="0 0 1200 224" width="100%" role="img" aria-label="Live Engineering Telemetry">
  <defs>
    <linearGradient id="tbg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#070C18"/>
      <stop offset="100%" stop-color="#0D1528"/>
    </linearGradient>
    <linearGradient id="tstroke" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.45"/>
      <stop offset="50%" stop-color="#818CF8" stop-opacity="0.25"/>
      <stop offset="100%" stop-color="#34D399" stop-opacity="0.45"/>
    </linearGradient>
  </defs>
  <style>
    .h {{ font-family: {FONT_SANS}; font-weight: 700; }}
    .mono {{ font-family: {FONT_MONO}; }}
    .pulse {{ animation: p 2.2s ease-in-out infinite; }}
    @keyframes p {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0.35; }} }}
  </style>
  <rect width="1200" height="224" rx="18" fill="url(#tbg)"/>
  <rect x="1" y="1" width="1198" height="222" rx="17" fill="none" stroke="url(#tstroke)" stroke-width="1.4"/>
  <circle cx="48" cy="36" r="4.5" fill="#34D399" class="pulse"/>
  <text x="62" y="40" fill="#E2E8F0" font-size="12" class="mono" letter-spacing="1.4">LIVE TELEMETRY // AUTO-SYNCED VIA GITHUB ACTIONS</text>
  <text x="1160" y="40" text-anchor="end" fill="#64748B" font-size="11" class="mono">UPDATED {m["updated_utc"]}</text>
  <g transform="translate(40, 58)">
    <rect x="0" y="0" width="262" height="74" rx="12" fill="#0A1122" stroke="#1E293B"/>
    <text x="18" y="25" fill="#64748B" font-size="10" class="mono" letter-spacing="1.2">PUBLIC REPOSITORIES</text>
    <text x="18" y="56" fill="#F8FAFC" font-size="28" class="h">{m["public_repos"]}</text>
    <rect x="286" y="0" width="262" height="74" rx="12" fill="#0A1122" stroke="#1E293B"/>
    <text x="304" y="25" fill="#64748B" font-size="10" class="mono" letter-spacing="1.2">TOTAL STARS</text>
    <text x="304" y="56" fill="#38BDF8" font-size="28" class="h">{m["total_stars"]}</text>
    <rect x="572" y="0" width="262" height="74" rx="12" fill="#0A1122" stroke="#1E293B"/>
    <text x="590" y="25" fill="#64748B" font-size="10" class="mono" letter-spacing="1.2">FOLLOWERS</text>
    <text x="590" y="56" fill="#818CF8" font-size="28" class="h">{m["followers"]}</text>
    <rect x="858" y="0" width="262" height="74" rx="12" fill="#0A1122" stroke="#34D399" stroke-opacity="0.35"/>
    <text x="876" y="25" fill="#64748B" font-size="10" class="mono" letter-spacing="1.2">LATEST ACTIVE BUILD</text>
    <text x="876" y="54" fill="#34D399" font-size="20" class="mono" font-weight="700">{safe_repo}</text>
  </g>
  {"".join(segments)}
  {"".join(legend)}
</svg>'''
    write_svg("telemetry.svg", svg)


def build_footer():
    svg = f'''<svg xmlns="{SVG_NS}" viewBox="0 0 1200 84" width="100%" role="img" aria-label="Acheev Footer">
  <defs>
    <linearGradient id="fbg" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#050814"/>
      <stop offset="50%" stop-color="#0B1224"/>
      <stop offset="100%" stop-color="#050814"/>
    </linearGradient>
    <linearGradient id="fline" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38BDF8" stop-opacity="0"/>
      <stop offset="50%" stop-color="#38BDF8" stop-opacity="0.85"/>
      <stop offset="100%" stop-color="#34D399" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <rect width="1200" height="84" rx="16" fill="url(#fbg)" stroke="#1E293B" stroke-width="1"/>
  <path d="M 0 22 Q 300 4 600 22 T 1200 22" fill="none" stroke="url(#fline)" stroke-width="1.6">
    <animate attributeName="d" values="M 0 22 Q 300 4 600 22 T 1200 22;M 0 22 Q 300 40 600 22 T 1200 22;M 0 22 Q 300 4 600 22 T 1200 22" dur="6s" repeatCount="indefinite"/>
  </path>
  <text x="600" y="54" text-anchor="middle" fill="#94A3B8" font-size="12" font-family="{FONT_MONO}" letter-spacing="2">
    @ACHEEV_D  //  HANDCRAFTED ANIMATED SVG + LIVE GITHUB ACTIONS TELEMETRY
  </text>
</svg>'''
    write_svg("footer.svg", svg)


def main():
    build_hero()
    build_cards()
    build_telemetry(fetch_metrics())
    build_footer()
    print(f"Generated all custom animated SVGs in {OUT_ASSETS}/ for {USERNAME}")


if __name__ == "__main__":
    main()
