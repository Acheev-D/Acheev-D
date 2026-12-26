#!/usr/bin/env python3
"""Builds an editorial, minimalist animated SVG profile and live telemetry for Acheev-D."""
import base64
import html
import json
import os
import subprocess
from datetime import datetime, timezone

USERNAME = os.environ.get("GITHUB_REPOSITORY_OWNER", "Acheev-D")
OUT_ASSETS = os.environ.get("ASSETS_DIR", "assets")
PREVIEWS_DIR = os.environ.get("PREVIEWS_DIR", "/tmp/previews")
SVG_NS = "http://" + "www.w3.org/2000/svg"

FONT_SERIF = "Georgia, 'Iowan Old Style', 'Palatino Linotype', 'Times New Roman', serif"
FONT_SANS = "-apple-system, BlinkMacSystemFont, 'SF Pro Text', 'Helvetica Neue', 'Segoe UI', sans-serif"
FONT_MONO = "'SF Mono', 'JetBrains Mono', ui-monospace, Menlo, Consolas, monospace"

BG = "#0E0E10"
SURFACE = "#141417"
BORDER = "#242429"
TEXT_MAIN = "#F4F3EF"
TEXT_BODY = "#A8A8B3"
TEXT_MUTED = "#686873"
ACCENT = "#E07A5F"
ACCENT_SOFT = "#D4A373"

LANG_PALETTE = ["#E07A5F", "#D4A373", "#A8A8B3", "#52525B"]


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
    if len(latest_repo) > 22:
        latest_repo = latest_repo[:21] + "…"

    total_lang = sum(lang_counts.values()) or 1
    top_langs = sorted(lang_counts.items(), key=lambda kv: kv[1], reverse=True)[:4]
    lang_shares = [(k, round(v * 100 / total_lang)) for k, v in top_langs]

    return {
        "public_repos": public_repos,
        "total_stars": total_stars,
        "followers": followers,
        "latest_repo": latest_repo,
        "lang_shares": lang_shares or [("Python", 43), ("TypeScript", 25), ("JavaScript", 20), ("HTML", 12)],
        "updated_utc": datetime.now(timezone.utc).strftime("%b %d, %Y"),
    }


def write_svg(name, content):
    os.makedirs(OUT_ASSETS, exist_ok=True)
    with open(os.path.join(OUT_ASSETS, name), "w", encoding="utf-8") as f:
        f.write(content)


def cleanup_old_assets(keep_names):
    if not os.path.isdir(OUT_ASSETS):
        return
    for fn in os.listdir(OUT_ASSETS):
        if fn.endswith(".svg") and fn not in keep_names:
            os.remove(os.path.join(OUT_ASSETS, fn))


def build_hero():
    svg = f'''<svg xmlns="{SVG_NS}" viewBox="0 0 1200 356" width="100%" role="img" aria-label="Acheev — Editorial Profile">
  <defs>
    <clipPath id="hclip"><rect width="1200" height="356" rx="14"/></clipPath>
  </defs>
  <style>
    .serif {{ font-family: {FONT_SERIF}; }}
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
    .breathe {{ animation: br 4.2s ease-in-out infinite; }}
    .trace {{ stroke-dasharray: 960; stroke-dashoffset: 960; animation: draw 9s cubic-bezier(0.45, 0, 0.55, 1) infinite; }}
    .trace2 {{ stroke-dasharray: 720; stroke-dashoffset: 720; animation: draw2 12s cubic-bezier(0.45, 0, 0.55, 1) infinite; }}
    @keyframes br {{ 0%, 100% {{ opacity: 0.95; }} 50% {{ opacity: 0.3; }} }}
    @keyframes draw {{
      0% {{ stroke-dashoffset: 960; opacity: 0.25; }}
      45% {{ stroke-dashoffset: 0; opacity: 0.85; }}
      85% {{ stroke-dashoffset: 0; opacity: 0.85; }}
      100% {{ stroke-dashoffset: -960; opacity: 0.25; }}
    }}
    @keyframes draw2 {{
      0% {{ stroke-dashoffset: 720; opacity: 0.15; }}
      50% {{ stroke-dashoffset: 0; opacity: 0.45; }}
      100% {{ stroke-dashoffset: -720; opacity: 0.15; }}
    }}
  </style>
  <g clip-path="url(#hclip)">
    <rect width="1200" height="356" fill="{BG}"/>
    <text x="64" y="54" fill="{TEXT_MUTED}" font-size="14" class="mono" letter-spacing="1.8">NO. 01  /  MONOGRAPH</text>
    <text x="1136" y="54" text-anchor="end" fill="{TEXT_MUTED}" font-size="14" class="mono" letter-spacing="1.4">CSE CORE · 2025–2029</text>
    <line x1="64" y1="72" x2="1136" y2="72" stroke="{BORDER}" stroke-width="1"/>
    <text x="64" y="156" fill="{TEXT_MAIN}" font-size="62" class="serif" font-weight="400" letter-spacing="-0.8">Acheev</text>
    <text x="64" y="204" fill="{TEXT_BODY}" font-size="22" class="sans" font-weight="400">
      Exploring artificial intelligence and low-level systems —
    </text>
    <text x="64" y="236" fill="{TEXT_BODY}" font-size="22" class="sans" font-weight="400">
      building thoughtful software that quietly improves people&#39;s lives.
    </text>
    <line x1="64" y1="278" x2="730" y2="278" stroke="{BORDER}" stroke-width="1"/>
    <circle cx="71" cy="310" r="4" fill="{ACCENT}" class="breathe"/>
    <text x="88" y="315" fill="{TEXT_MAIN}" font-size="15.5" class="mono">Fact — I am trying.</text>
    <text x="330" y="315" fill="{TEXT_MUTED}" font-size="15.5" class="mono">/</text>
    <text x="354" y="315" fill="{TEXT_BODY}" font-size="15.5" class="mono">Location — Find if you can!</text>
    <g transform="translate(800, 102)">
      <line x1="0" y1="104" x2="320" y2="104" stroke="{BORDER}" stroke-width="0.8"/>
      <line x1="160" y1="10" x2="160" y2="198" stroke="{BORDER}" stroke-width="0.8"/>
      <circle cx="160" cy="104" r="78" fill="none" stroke="{BORDER}" stroke-width="0.8" stroke-dasharray="2 6"/>
      <path d="M 32 104 C 68 18, 122 190, 160 104 C 198 18, 252 190, 288 104"
            fill="none" stroke="{TEXT_MUTED}" stroke-width="1" class="trace2"/>
      <path id="harmonic" d="M 24 104 C 54 24, 86 184, 118 104 C 146 38, 174 170, 204 104 C 230 56, 256 148, 284 104 C 296 86, 308 118, 320 104"
            fill="none" stroke="{ACCENT}" stroke-width="1.6" stroke-linecap="round" class="trace"/>
      <circle r="3.4" fill="{TEXT_MAIN}">
        <animateMotion dur="9s" repeatCount="indefinite"><mpath href="#harmonic"/></animateMotion>
      </circle>
      <text x="160" y="220" text-anchor="middle" fill="{TEXT_MUTED}" font-size="12.5" class="mono" letter-spacing="1.5">HARMONIC · MOTION STUDY</text>
    </g>
    <rect x="0.5" y="0.5" width="1199" height="355" rx="13.5" fill="none" stroke="{BORDER}" stroke-width="1"/>
  </g>
</svg>'''
    write_svg("hero.svg", svg)


def build_preview_cards():
    cards = [
        ("preview-bureau99.svg", "bureau99.png", "bureau-99", "PLAY LIVE", "LAUNCH ↗", "heartbeat"),
        ("preview-responda.svg", "responda.png", "responda-demo", "LIVE DEMO", "OPEN ↗", "floatA"),
        ("preview-gst.svg", "gst.png", "gst-copilot", "LIVE APP", "OPEN ↗", "floatB"),
    ]
    for out_name, png_name, title, badge, cta, anim in cards:
        png_path = os.path.join(PREVIEWS_DIR, png_name)
        if os.path.isfile(png_path) and os.path.getsize(png_path) > 1000:
            with open(png_path, "rb") as f:
                b64 = base64.b64encode(f.read()).decode("ascii")
            screen_el = f'<image href="data:image/png;base64,{b64}" x="18" y="50" width="352" height="200" preserveAspectRatio="xMidYMid slice" clip-path="url(#sc)"/>'
        else:
            screen_el = f'<text x="194" y="156" text-anchor="middle" fill="{TEXT_MUTED}" font-size="14" class="mono">LIVE PREVIEW · {html.escape(title)}</text>'

        if anim == "heartbeat":
            anim_css = """
    .motion { transform-box: fill-box; transform-origin: center; animation: heartbeat 2.8s ease-in-out infinite; }
    .dotBeat { animation: dotPulse 2.8s ease-in-out infinite; }
    @keyframes heartbeat {
      0%, 100% { transform: scale(1) translateY(0px); }
      14% { transform: scale(1.018) translateY(-3px); }
      26% { transform: scale(1) translateY(0px); }
      38% { transform: scale(1.012) translateY(-2px); }
      52% { transform: scale(1) translateY(0px); }
    }
    @keyframes dotPulse { 0%, 100% { opacity: 0.4; } 14%, 38% { opacity: 1; } 26%, 52% { opacity: 0.4; } }"""
            dot_color = ACCENT
        elif anim == "floatA":
            anim_css = """
    .motion { animation: floatA 5.4s ease-in-out infinite; }
    .dotBeat { animation: dotPulse 3.6s ease-in-out infinite; }
    @keyframes floatA { 0%, 100% { transform: translateY(0px); } 50% { transform: translateY(-6px); } }
    @keyframes dotPulse { 0%, 100% { opacity: 0.45; } 50% { opacity: 1; } }"""
            dot_color = ACCENT_SOFT
        else:
            anim_css = """
    .motion { animation: floatB 6.2s ease-in-out infinite 0.9s; }
    .dotBeat { animation: dotPulse 4s ease-in-out infinite; }
    @keyframes floatB { 0%, 100% { transform: translateY(0px); } 50% { transform: translateY(-6px); } }
    @keyframes dotPulse { 0%, 100% { opacity: 0.45; } 50% { opacity: 1; } }"""
            dot_color = ACCENT_SOFT

        svg = f'''<svg xmlns="{SVG_NS}" viewBox="0 0 388 312" width="100%" role="img" aria-label="{html.escape(title)} live preview">
  <defs>
    <clipPath id="sc"><rect x="18" y="50" width="352" height="200" rx="8"/></clipPath>
    <clipPath id="cc"><rect x="6" y="10" width="376" height="292" rx="14"/></clipPath>
  </defs>
  <style>
    .serif {{ font-family: {FONT_SERIF}; }}
    .mono {{ font-family: {FONT_MONO}; }}
    {anim_css}
  </style>
  <g class="motion">
    <g clip-path="url(#cc)">
      <rect x="6" y="10" width="376" height="292" rx="14" fill="{SURFACE}"/>
      <circle cx="24" cy="30" r="3.2" fill="#3F3F46"/>
      <circle cx="37" cy="30" r="3.2" fill="#3F3F46"/>
      <circle cx="50" cy="30" r="3.2" fill="#3F3F46"/>
      <circle cx="264" cy="30" r="3.6" fill="{dot_color}" class="dotBeat"/>
      <text x="275" y="34" fill="{dot_color}" font-size="12.5" class="mono" letter-spacing="1">{badge}</text>
      <rect x="18" y="50" width="352" height="200" rx="8" fill="{BG}" stroke="{BORDER}" stroke-width="1"/>
      {screen_el}
      <text x="20" y="282" fill="{TEXT_MAIN}" font-size="20" class="serif">{html.escape(title)}</text>
      <text x="368" y="282" text-anchor="end" fill="{TEXT_BODY}" font-size="13" class="mono" letter-spacing="0.8">{cta}</text>
    </g>
    <rect x="6.5" y="10.5" width="375" height="291" rx="13.5" fill="none" stroke="{BORDER}" stroke-width="1"/>
  </g>
</svg>'''
        write_svg(out_name, svg)


def build_manifesto():
    svg = f'''<svg xmlns="{SVG_NS}" viewBox="0 0 1200 280" width="100%" role="img" aria-label="Focus and Philosophy">
  <defs><clipPath id="mclip"><rect width="1200" height="280" rx="14"/></clipPath></defs>
  <style>
    .serif {{ font-family: {FONT_SERIF}; }}
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
  </style>
  <g clip-path="url(#mclip)">
    <rect width="1200" height="280" fill="{SURFACE}"/>
    <text x="64" y="46" fill="{TEXT_MUTED}" font-size="14" class="mono" letter-spacing="1.8">NO. 02  /  WHAT I THINK ABOUT</text>
    <line x1="64" y1="64" x2="1136" y2="64" stroke="{BORDER}" stroke-width="1"/>
    <g transform="translate(64, 102)">
      <text x="0" y="0" fill="{ACCENT}" font-size="14" class="mono" letter-spacing="1.4">01  SYSTEMS</text>
      <text x="0" y="38" fill="{TEXT_MAIN}" font-size="23" class="serif">Zero-bloat craft</text>
      <text x="0" y="74" fill="{TEXT_BODY}" font-size="17" class="sans">Writing close to the metal in</text>
      <text x="0" y="100" fill="{TEXT_BODY}" font-size="17" class="sans">WebAssembly &amp; Python — favoring</text>
      <text x="0" y="126" fill="{TEXT_BODY}" font-size="17" class="sans">clarity and speed over bloat.</text>
    </g>
    <line x1="416" y1="88" x2="416" y2="244" stroke="{BORDER}" stroke-width="1"/>
    <g transform="translate(448, 102)">
      <text x="0" y="0" fill="{ACCENT_SOFT}" font-size="14" class="mono" letter-spacing="1.4">02  APPLIED AI</text>
      <text x="0" y="38" fill="{TEXT_MAIN}" font-size="23" class="serif">Agents with restraint</text>
      <text x="0" y="74" fill="{TEXT_BODY}" font-size="17" class="sans">Pairing deterministic rules with</text>
      <text x="0" y="100" fill="{TEXT_BODY}" font-size="17" class="sans">human checkpoints so AI stays</text>
      <text x="0" y="126" fill="{TEXT_BODY}" font-size="17" class="sans">transparent and trustworthy.</text>
    </g>
    <line x1="784" y1="88" x2="784" y2="244" stroke="{BORDER}" stroke-width="1"/>
    <g transform="translate(816, 102)">
      <text x="0" y="0" fill="{TEXT_BODY}" font-size="14" class="mono" letter-spacing="1.4">03  PURPOSE</text>
      <text x="0" y="38" fill="{TEXT_MAIN}" font-size="23" class="serif">Built for real life</text>
      <text x="0" y="74" fill="{TEXT_BODY}" font-size="17" class="sans">From local medicine access to</text>
      <text x="0" y="100" fill="{TEXT_BODY}" font-size="17" class="sans">energy grids — technology only</text>
      <text x="0" y="126" fill="{TEXT_BODY}" font-size="17" class="sans">matters when it helps people.</text>
    </g>
    <rect x="0.5" y="0.5" width="1199" height="279" rx="13.5" fill="none" stroke="{BORDER}" stroke-width="1"/>
  </g>
</svg>'''
    write_svg("manifesto.svg", svg)


def build_work_rows():
    rows = [
        ("work-01.svg", "01", "responda-demo", "AI-assisted healthcare coordination MVP with FastAPI, DenseNet-121, and React.", "FASTAPI · REACT"),
        ("work-02.svg", "02", "bureau-99", "Interactive 3D browser game built in HTML/JS and deployed live on Vercel.", "HTML · GAME"),
        ("work-03.svg", "03", "wasm-vector-lite", "Zero-dependency Wasm vector DB with 1-bit binary quantization for browser RAG.", "WASM · JS"),
        ("work-04.svg", "04", "kinetix-ui", "95-byte gzipped WebAssembly spring physics engine from a custom DSL.", "WASM · PHYSICS"),
        ("work-05.svg", "05", "MedFinder", "Real-time last-mile medicine availability network with 60s pharmacy checks.", "TS · REACT"),
        ("work-06.svg", "06", "offer-lens", "Founder-first AI agent for auditing investor term sheets with 2 checkpoints.", "AI AGENTS · TS"),
    ]
    for fn, num, title, desc, meta in rows:
        svg = f'''<svg xmlns="{SVG_NS}" viewBox="0 0 1200 90" width="100%" role="img" aria-label="{title}">
  <style>
    .serif {{ font-family: {FONT_SERIF}; }}
    .sans {{ font-family: {FONT_SANS}; }}
    .mono {{ font-family: {FONT_MONO}; }}
  </style>
  <rect width="1200" height="90" rx="10" fill="{BG}" stroke="{BORDER}" stroke-width="1"/>
  <text x="34" y="51" fill="{ACCENT}" font-size="15" class="mono" letter-spacing="1">{num}</text>
  <text x="82" y="52" fill="{TEXT_MAIN}" font-size="22" class="serif">{title}</text>
  <text x="304" y="51" fill="{TEXT_BODY}" font-size="16.5" class="sans">{desc}</text>
  <text x="1126" y="50" text-anchor="end" fill="{TEXT_MUTED}" font-size="13.5" class="mono" letter-spacing="1">{meta}</text>
  <text x="1164" y="52" text-anchor="end" fill="{TEXT_MAIN}" font-size="19" class="sans">↗</text>
</svg>'''
        write_svg(fn, svg)


def build_telemetry(m):
    bar_x, bar_w, cur_x = 64, 1072, 64
    segments, legend = [], []
    total_pct = sum(p for _, p in m["lang_shares"]) or 100
    for idx, (lang, pct) in enumerate(m["lang_shares"]):
        safe_lang = html.escape(str(lang), quote=True)
        w = max(36, int(bar_w * (pct / total_pct)))
        if idx == len(m["lang_shares"]) - 1:
            w = max(20, (bar_x + bar_w) - cur_x)
        color = LANG_PALETTE[idx % len(LANG_PALETTE)]
        segments.append(f'<rect x="{cur_x}" y="122" width="{max(4, w - 3)}" height="6" rx="3" fill="{color}"/>')
        lx = 64 + idx * 205
        legend.append(
            f'<circle cx="{lx + 5}" cy="152" r="4" fill="{color}"/>'
            f'<text x="{lx + 18}" y="157" fill="{TEXT_BODY}" font-size="14.5" class="mono">{safe_lang} {pct}%</text>'
        )
        cur_x += w

    safe_repo = html.escape(str(m["latest_repo"]), quote=True)
    safe_date = html.escape(str(m["updated_utc"]), quote=True)

    svg = f'''<svg xmlns="{SVG_NS}" viewBox="0 0 1200 184" width="100%" role="img" aria-label="Live Activity Pulse">
  <style>
    .mono {{ font-family: {FONT_MONO}; }}
    .breathe {{ animation: p 3.4s ease-in-out infinite; }}
    @keyframes p {{ 0%, 100% {{ opacity: 0.95; }} 50% {{ opacity: 0.25; }} }}
  </style>
  <rect width="1200" height="184" rx="14" fill="{SURFACE}" stroke="{BORDER}" stroke-width="1"/>
  <circle cx="69" cy="40" r="4" fill="{ACCENT}" class="breathe"/>
  <text x="86" y="45" fill="{TEXT_MUTED}" font-size="14" class="mono" letter-spacing="1.8">NO. 03  /  LIVE PULSE</text>
  <text x="1136" y="45" text-anchor="end" fill="{TEXT_MUTED}" font-size="14" class="mono">SYNCED {safe_date}</text>
  <line x1="64" y1="62" x2="1136" y2="62" stroke="{BORDER}" stroke-width="1"/>
  <text x="64" y="98" fill="{TEXT_MAIN}" font-size="19" class="mono">{m["public_repos"]} <tspan fill="{TEXT_MUTED}" font-size="14.5">REPOS</tspan></text>
  <text x="235" y="98" fill="{TEXT_MAIN}" font-size="19" class="mono">{m["total_stars"]} <tspan fill="{TEXT_MUTED}" font-size="14.5">STARS</tspan></text>
  <text x="395" y="98" fill="{TEXT_MAIN}" font-size="19" class="mono">{m["followers"]} <tspan fill="{TEXT_MUTED}" font-size="14.5">FOLLOWERS</tspan></text>
  <text x="1136" y="98" text-anchor="end" fill="{TEXT_MUTED}" font-size="14.5" class="mono">LATEST WORK  <tspan fill="{TEXT_MAIN}" font-size="17">{safe_repo}</tspan></text>
  {"".join(segments)}
  {"".join(legend)}
</svg>'''
    write_svg("telemetry.svg", svg)


def build_footer():
    svg = f'''<svg xmlns="{SVG_NS}" viewBox="0 0 1200 72" width="100%" role="img" aria-label="Connect with Acheev">
  <style>.mono {{ font-family: {FONT_MONO}; }}</style>
  <rect width="1200" height="72" rx="12" fill="{BG}" stroke="{BORDER}" stroke-width="1"/>
  <text x="64" y="42" fill="{TEXT_MUTED}" font-size="14.5" class="mono" letter-spacing="1.2">X / TWITTER — @ACHEEV_D</text>
  <text x="1136" y="42" text-anchor="end" fill="{TEXT_BODY}" font-size="14.5" class="mono" letter-spacing="1.2">HANDCRAFTED SVG · NO THIRD-PARTY WIDGETS ↗</text>
</svg>'''
    write_svg("footer.svg", svg)


def main():
    keep = {
        "hero.svg",
        "preview-bureau99.svg",
        "preview-responda.svg",
        "preview-gst.svg",
        "manifesto.svg",
        "work-01.svg",
        "work-02.svg",
        "work-03.svg",
        "work-04.svg",
        "work-05.svg",
        "work-06.svg",
        "telemetry.svg",
        "footer.svg",
    }
    cleanup_old_assets(keep)
    build_hero()
    build_preview_cards()
    build_manifesto()
    build_work_rows()
    build_telemetry(fetch_metrics())
    build_footer()
    print(f"Generated {len(keep)} editorial SVGs in {OUT_ASSETS}/ for {USERNAME}")


if __name__ == "__main__":
    main()
