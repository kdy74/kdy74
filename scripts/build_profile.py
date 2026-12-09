#!/usr/bin/env python3
"""Generate honest, animated dual-theme Bento & illustrated SVGs for the kdy74 GitHub profile.

Uses bundled official Simple Icons vector paths (scripts/brand_icons.json).
Zero fabricated projects, articles, or commit statistics.
Pure Python standard library; deterministic output with content-hashed filenames.
"""
from __future__ import annotations

import hashlib
import json
import math
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "generated"
ICONS_PATH = Path(__file__).resolve().parent / "brand_icons.json"
BRAND_ICONS: dict[str, str] = json.loads(ICONS_PATH.read_text(encoding="utf-8"))

W = 880

# ── Palettes ──────────────────────────────────────────────────────────────────
THEMES: dict[str, dict[str, str]] = {
    "dark": dict(
        CANVAS="#0D1117",
        CARD="#131923",
        CARD2="#192130",
        CARD3="#202A3D",
        BORDER="#263144",
        BORDER_HI="#364660",
        GRID="#1C2536",
        INK="#F1F5F9",
        INK2="#CBD5E1",
        MUTED="#8494AB",
        FAINT="#52627A",
        ACCENT="#F59E0B",
        CYAN="#38BDF8",
        VIOLET="#A78BFA",
        EMERALD="#34D399",
        ROSE="#FB7185",
        OK="#3FB950",
        OK_BG="#102819",
        OK_BD="#225433",
        CODE_BG="#0B0F17",
        GLOW_OP="0.18",
        CARD_GLOW="0.14",
    ),
    "light": dict(
        CANVAS="#FFFFFF",
        CARD="#F8FAFC",
        CARD2="#F1F5F9",
        CARD3="#E2E8F0",
        BORDER="#DCE4EE",
        BORDER_HI="#C5D2E2",
        GRID="#E5ECF5",
        INK="#0F172A",
        INK2="#334155",
        MUTED="#64748B",
        FAINT="#94A3B8",
        ACCENT="#D97706",
        CYAN="#0284C7",
        VIOLET="#7C3AED",
        EMERALD="#059669",
        ROSE="#E11D48",
        OK="#1A7F37",
        OK_BG="#EAF8EE",
        OK_BD="#A7DFB7",
        CODE_BG="#0F172A",
        GLOW_OP="0.10",
        CARD_GLOW="0.09",
    ),
}

SANS = "-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Inter', 'Segoe UI', Helvetica, Arial, sans-serif"
SERIF = "Georgia, 'Iowan Old Style', 'Palatino Linotype', serif"
MONO = "'SF Mono', 'JetBrains Mono', ui-monospace, 'Cascadia Code', Menlo, Consolas, monospace"


def t(s: object) -> str:
    return escape(str(s), quote=True)


def svg_wrap(w: int, h: int, body: str, extra_css: str = "", title: str = "") -> str:
    title_tag = f"<title>{t(title)}</title>\n" if title else ""
    css = (
        f"text{{font-family:{SANS}}}"
        f".serif{{font-family:{SERIF}}}"
        f".mono{{font-family:{MONO}}}"
        f"{extra_css}"
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" fill="none" role="img">\n'
        f"{title_tag}<style>{css}</style>\n{body}\n</svg>\n"
    )


def brand_icon(slug: str, x: float, y: float, size: float, fill: str = "#FFFFFF") -> str:
    """Render an authentic 24x24 Simple Icon path scaled cleanly to `size`."""
    d = BRAND_ICONS.get(slug, "")
    if not d:
        return ""
    scale = size / 24.0
    return f'<g transform="translate({x:.2f} {y:.2f}) scale({scale:.4f})"><path d="{d}" fill="{fill}"/></g>'


# ── 00. ANIMATED HERO WORKSTATION BANNER ──────────────────────────────────────
def build_hero(c: dict[str, str], is_dark: bool) -> str:
    h = 384
    css = (
        ".led{animation:ledP 2.2s ease-in-out infinite}"
        "@keyframes ledP{0%,100%{opacity:1}50%{opacity:.25}}"
        ".cursor{animation:blink 1.05s steps(2,end) infinite}"
        "@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}"
        ".floatA{animation:fA 4.2s ease-in-out infinite}"
        ".floatB{animation:fB 5.0s ease-in-out infinite}"
        ".floatC{animation:fC 4.6s ease-in-out infinite}"
        "@keyframes fA{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}"
        "@keyframes fB{0%,100%{transform:translateY(0)}50%{transform:translateY(6px)}}"
        "@keyframes fC{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}"
        ".orbA{animation:oA 9s ease-in-out infinite}"
        ".orbB{animation:oB 11s ease-in-out infinite}"
        "@keyframes oA{0%,100%{transform:translate(0,0)}50%{transform:translate(16px,-10px)}}"
        "@keyframes oB{0%,100%{transform:translate(0,0)}50%{transform:translate(-14px,12px)}}"
        ".scan{animation:scanX 5.5s ease-in-out infinite}"
        "@keyframes scanX{0%{transform:translateX(-260px);opacity:0}15%{opacity:1}85%{opacity:1}100%{transform:translateX(880px);opacity:0}}"
        ".tw1{animation:tw 3.2s ease-in-out infinite}.tw2{animation:tw 4.1s ease-in-out infinite 1.1s}.tw3{animation:tw 2.8s ease-in-out infinite .6s}"
        "@keyframes tw{0%,100%{opacity:.9;transform:scale(1)}50%{opacity:.2;transform:scale(.7)}}"
        ".eq1{animation:eqA 1.1s ease-in-out infinite;transform-origin:542px 334px}"
        ".eq2{animation:eqB 0.9s ease-in-out infinite .15s;transform-origin:552px 334px}"
        ".eq3{animation:eqA 1.25s ease-in-out infinite .3s;transform-origin:562px 334px}"
        ".eq4{animation:eqB 1.0s ease-in-out infinite .45s;transform-origin:572px 334px}"
        ".eq5{animation:eqA 1.15s ease-in-out infinite .2s;transform-origin:582px 334px}"
        ".eq6{animation:eqB 0.95s ease-in-out infinite .5s;transform-origin:592px 334px}"
        ".eq7{animation:eqA 1.3s ease-in-out infinite .1s;transform-origin:602px 334px}"
        "@keyframes eqA{0%,100%{transform:scaleY(.35)}50%{transform:scaleY(1)}}"
        "@keyframes eqB{0%,100%{transform:scaleY(.95)}50%{transform:scaleY(.28)}}"
        ".codePulse{animation:cp 3.6s ease-in-out infinite}"
        "@keyframes cp{0%,100%{opacity:.95}50%{opacity:.55}}"
        ".spinSlow{animation:sp 14s linear infinite;transform-origin:755px 62px}"
        "@keyframes sp{from{transform:rotate(0deg)}to{transform:rotate(360deg)}}"
        ".sigPath{stroke-dasharray:12 58;animation:sFlow 2.2s linear infinite}"
        "@keyframes sFlow{from{stroke-dashoffset:70}to{stroke-dashoffset:0}}"
    )

    code_lines = [
        (0, [(24, "#C084FC"), (46, "#38BDF8"), (14, "#94A3B8"), (38, "#F59E0B")]),
        (14, [(10, "none"), (28, "#F472B6"), (52, "#E2E8F0"), (26, "#34D399")]),
        (28, [(10, "none"), (36, "#38BDF8"), (16, "#94A3B8"), (64, "#FBBF24")]),
        (42, [(18, "none"), (22, "#C084FC"), (42, "#34D399"), (34, "#60A5FA")]),
        (56, [(18, "none"), (48, "#E2E8F0"), (30, "#F97316"), (22, "#38BDF8")]),
        (70, [(10, "none"), (16, "#94A3B8")]),
        (84, [(30, "#C084FC"), (54, "#34D399"), (28, "#38BDF8")]),
        (98, [(12, "none"), (40, "#F59E0B"), (24, "#F472B6"), (46, "#E2E8F0")]),
        (112, [(12, "none"), (56, "#38BDF8"), (34, "#34D399")]),
    ]
    code_svg = []
    for idx, (dy, segs) in enumerate(code_lines):
        cy = 117 + dy
        cx = 594
        cls = ' class="codePulse"' if idx in (2, 4, 7) else ""
        code_svg.append(
            f'<text x="584" y="{cy + 4.5}" class="mono" font-size="7.5" fill="#475569" text-anchor="end">{idx + 1:02d}</text>'
        )
        for sw, col in segs:
            if col != "none":
                code_svg.append(
                    f'<rect{cls} x="{cx}" y="{cy}" width="{sw}" height="5.5" rx="2.7" fill="{col}" opacity="0.9"/>'
                )
            cx += sw + 5

    hero_pills = [
        ("rust", "Systems & API", "#EA580C", "#2A160D" if is_dark else "#FFF1EB", "#7C2D12" if is_dark else "#FDBA74"),
        ("pytorch", "AI & Agents", "#A855F7", "#211432" if is_dark else "#F5F0FF", "#581C87" if is_dark else "#D8B4FE"),
        ("react", "Web & Native", "#0EA5E9", "#0D2233" if is_dark else "#EFF8FF", "#0C4A6E" if is_dark else "#7DD3FC"),
        ("kubernetes", "Cloud & Ops", "#10B981", "#0C261E" if is_dark else "#ECFDF5", "#065F46" if is_dark else "#6EE7B7"),
    ]
    pill_svg = []
    px = 34.0
    for slug, lbl, col, bg, bd in hero_pills:
        pw = round(len(lbl) * 5.9 + 33)
        pill_svg.append(
            f'<rect x="{px:.1f}" y="318" width="{pw}" height="28" rx="8" fill="{bg}" stroke="{bd}" stroke-width="1"/>'
            f'{brand_icon(slug, px + 8, 325, 13.5, col)}'
            f'<text x="{px + 26:.1f}" y="335.6" font-size="10.4" font-weight="650" fill="{c["INK"]}">{t(lbl)}</text>'
        )
        px += pw + 7

    name_g1 = "#FFFFFF" if is_dark else "#0F172A"
    name_g2 = "#93C5FD" if is_dark else "#1D4ED8"

    body = f"""
<defs>
  <clipPath id="h-clip"><rect x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="18"/></clipPath>
  <pattern id="h-grid" width="24" height="24" patternUnits="userSpaceOnUse">
    <path d="M24 0H0V24" fill="none" stroke="{c['GRID']}" stroke-width="0.8"/>
  </pattern>
  <radialGradient id="g-cyan" cx="20%" cy="22%" r="55%">
    <stop offset="0%" stop-color="#38BDF8" stop-opacity="{c['GLOW_OP']}"/>
    <stop offset="100%" stop-color="#38BDF8" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="g-violet" cx="80%" cy="30%" r="52%">
    <stop offset="0%" stop-color="#A855F7" stop-opacity="{c['GLOW_OP']}"/>
    <stop offset="100%" stop-color="#A855F7" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="g-amber" cx="65%" cy="92%" r="48%">
    <stop offset="0%" stop-color="#F59E0B" stop-opacity="0.14"/>
    <stop offset="100%" stop-color="#F59E0B" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="name-grad" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="{name_g1}"/>
    <stop offset="100%" stop-color="{name_g2}"/>
  </linearGradient>
  <linearGradient id="scan-beam" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0%" stop-color="#38BDF8" stop-opacity="0"/>
    <stop offset="45%" stop-color="#38BDF8" stop-opacity="0.9"/>
    <stop offset="65%" stop-color="#A855F7" stop-opacity="0.9"/>
    <stop offset="100%" stop-color="#F59E0B" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="screen-glow" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#1E293B"/>
    <stop offset="100%" stop-color="#0B0F17"/>
  </linearGradient>
  <linearGradient id="spark-area" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#34D399" stop-opacity="0.35"/>
    <stop offset="100%" stop-color="#34D399" stop-opacity="0"/>
  </linearGradient>
</defs>

<g clip-path="url(#h-clip)">
  <rect width="{W}" height="{h}" fill="{c['CARD']}"/>
  <rect width="{W}" height="{h}" fill="url(#h-grid)" opacity="0.6"/>
  <g class="orbA"><rect width="{W}" height="{h}" fill="url(#g-cyan)"/></g>
  <g class="orbB"><rect width="{W}" height="{h}" fill="url(#g-violet)"/></g>
  <rect width="{W}" height="{h}" fill="url(#g-amber)"/>

  <!-- Animated top scanning aurora beam -->
  <rect class="scan" x="0" y="0" width="260" height="2.4" fill="url(#scan-beam)"/>

  <!-- Top Live Status Pill -->
  <rect x="34" y="26" width="286" height="26" rx="13" fill="{c['OK_BG']}" stroke="{c['OK_BD']}" stroke-width="1"/>
  <circle class="led" cx="49" cy="39" r="3.6" fill="{c['OK']}"/>
  <text x="61" y="42.5" class="mono" font-size="10" font-weight="700" fill="{c['OK']}" letter-spacing="0.8">HANOI, VIETNAM · OPEN TO BUILD</text>

  <!-- Eyebrow + Vibrant Tri-Dot Accent -->
  <text x="34" y="84" class="mono" font-size="11" font-weight="700" fill="{c['MUTED']}" letter-spacing="2">HEY THERE, I'M</text>
  <circle cx="176" cy="80" r="4" fill="#F97316"/>
  <circle cx="188" cy="80" r="4" fill="#38BDF8"/>
  <circle cx="200" cy="80" r="4" fill="#22C55E"/>

  <!-- Hero Name -->
  <text x="31" y="148" font-size="68" font-weight="850" fill="url(#name-grad)" letter-spacing="-3">penguy<tspan fill="#F59E0B">.</tspan></text>
  <text x="34" y="180" font-size="18.5" font-weight="700" fill="{c['INK']}">Full-Stack, AI &amp; Systems Engineer</text>
  <text x="34" y="206" font-size="13.5" fill="{c['INK2']}">Engineering end-to-end software — from backend systems,</text>
  <text x="34" y="226" font-size="13.5" fill="{c['INK2']}">AI workflows &amp; cloud infra to web, desktop &amp; mobile UI.</text>

  <!-- Animated Live Terminal Bar -->
  <rect x="34" y="252" width="440" height="40" rx="10" fill="{c['CODE_BG']}" stroke="{c['BORDER_HI']}" stroke-width="1"/>
  <circle cx="50" cy="272" r="3.5" fill="#FF5F56"/>
  <circle cx="62" cy="272" r="3.5" fill="#FFBD2E"/>
  <circle cx="74" cy="272" r="3.5" fill="#27C93F"/>
  <text x="90" y="276" class="mono" font-size="11.2" font-weight="600" fill="#34D399">$</text>
  <text x="103" y="276" class="mono" font-size="11.2" fill="#E2E8F0">build --stack=<tspan fill="#38BDF8">"ts · rust · go · py · ai"</tspan></text>
  <rect class="cursor" x="454" y="264" width="7.5" height="15" rx="1.5" fill="#38BDF8"/>

  <!-- Bottom-left 4 capability logo pills -->
  {''.join(pill_svg)}

  <!-- ═══ RIGHT SIDE: BESPOKE ANIMATED WORKSTATION ILLUSTRATION ═══ -->

  <circle cx="678" cy="182" r="144" stroke="{c['BORDER_HI']}" stroke-width="1" stroke-dasharray="4 7" opacity="0.55"/>
  <circle cx="678" cy="182" r="110" stroke="{c['CYAN']}" stroke-width="0.9" stroke-dasharray="2 8" opacity="0.32"/>

  <!-- Twinkling vector sparkles -->
  <g transform="translate(506 178)">
    <g class="tw1"><path d="M0 -7 L1.8 -1.8 L7 0 L1.8 1.8 L0 7 L-1.8 1.8 L-7 0 L-1.8 -1.8 Z" fill="#F59E0B"/></g>
  </g>
  <g transform="translate(848 158)">
    <g class="tw2"><path d="M0 -6 L1.5 -1.5 L6 0 L1.5 1.5 L0 6 L-1.5 1.5 L-6 0 L-1.5 -1.5 Z" fill="#38BDF8"/></g>
  </g>
  <g transform="translate(838 258)">
    <g class="tw3"><path d="M0 -5 L1.3 -1.3 L5 0 L1.3 1.3 L0 5 L-1.3 1.3 L-5 0 L-1.3 -1.3 Z" fill="#A78BFA"/></g>
  </g>

  <!-- Main Ultrawide Monitor Frame -->
  <rect x="528" y="80" width="298" height="186" rx="13" fill="url(#screen-glow)" stroke="{c['BORDER_HI']}" stroke-width="1.5"/>
  <rect x="534" y="86" width="286" height="174" rx="9" fill="#0B101B" stroke="#1E293B" stroke-width="1"/>

  <!-- IDE Titlebar -->
  <path d="M534 106h286" stroke="#1E293B" stroke-width="1"/>
  <circle cx="547" cy="96" r="3.2" fill="#FF5F56"/>
  <circle cx="558" cy="96" r="3.2" fill="#FFBD2E"/>
  <circle cx="569" cy="96" r="3.2" fill="#27C93F"/>
  <rect x="586" y="90" width="84" height="14" rx="4" fill="#162032"/>
  <text x="595" y="100" class="mono" font-size="8.2" fill="#93C5FD">workspace.ts</text>
  <text x="808" y="100" class="mono" font-size="8" fill="#34D399" text-anchor="end">● READY</text>

  <!-- IDE Sidebar File Tree -->
  <line x1="572" y1="106" x2="572" y2="260" stroke="#1E293B" stroke-width="1"/>
  <rect x="542" y="116" width="22" height="4.5" rx="2" fill="#38BDF8" opacity="0.7"/>
  <rect x="545" y="128" width="19" height="4" rx="2" fill="#475569"/>
  <rect x="545" y="138" width="16" height="4" rx="2" fill="#475569"/>
  <rect x="542" y="150" width="21" height="4.5" rx="2" fill="#A78BFA" opacity="0.8"/>
  <rect x="545" y="162" width="18" height="4" rx="2" fill="#475569"/>
  <rect x="545" y="172" width="15" height="4" rx="2" fill="#475569"/>
  <rect x="542" y="184" width="22" height="4.5" rx="2" fill="#F59E0B" opacity="0.75"/>
  <rect x="545" y="196" width="17" height="4" rx="2" fill="#475569"/>

  <!-- Animated Code Lines inside IDE -->
  {''.join(code_svg)}
  <rect class="cursor" x="706" y="229" width="5.5" height="8" rx="1" fill="#34D399"/>

  <!-- Mini Signal Pulse Overlay inside IDE bottom-right -->
  <rect x="724" y="198" width="88" height="52" rx="7" fill="#111927" stroke="#243247" stroke-width="1"/>
  <text x="732" y="211" class="mono" font-size="7.5" fill="#94A3B8">BUILD</text>
  <text x="805" y="211" class="mono" font-size="7.8" font-weight="700" fill="#34D399" text-anchor="end">PASS</text>
  <path d="M731 241 C742 239, 748 223, 760 227 C772 231, 779 218, 791 221 C798 223, 801 217, 806 219 L806 244 L731 244 Z" fill="url(#spark-area)"/>
  <path d="M731 241 C742 239, 748 223, 760 227 C772 231, 779 218, 791 221 C798 223, 801 217, 806 219" stroke="#34D399" stroke-width="1.6" stroke-linecap="round"/>
  <path class="sigPath" d="M731 241 C742 239, 748 223, 760 227 C772 231, 779 218, 791 221 C798 223, 801 217, 806 219" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round"/>

  <!-- Monitor Stand & Sleek Base -->
  <path d="M664 266 L690 266 L695 288 L659 288 Z" fill="{c['CARD3']}" stroke="{c['BORDER_HI']}" stroke-width="1"/>
  <rect x="634" y="288" width="86" height="6" rx="3" fill="{c['BORDER_HI']}"/>
  <line x1="518" y1="295" x2="844" y2="295" stroke="{c['BORDER']}" stroke-width="1"/>

  <!-- Live Animated Equalizer Bars -->
  <rect x="528" y="308" width="90" height="36" rx="9" fill="{c['CARD2']}" stroke="{c['BORDER']}" stroke-width="1"/>
  <rect class="eq1" x="540" y="316" width="5" height="18" rx="2.5" fill="#38BDF8"/>
  <rect class="eq2" x="550" y="314" width="5" height="20" rx="2.5" fill="#60A5FA"/>
  <rect class="eq3" x="560" y="315" width="5" height="19" rx="2.5" fill="#A78BFA"/>
  <rect class="eq4" x="570" y="313" width="5" height="21" rx="2.5" fill="#F472B6"/>
  <rect class="eq5" x="580" y="316" width="5" height="18" rx="2.5" fill="#F59E0B"/>
  <rect class="eq6" x="590" y="314" width="5" height="20" rx="2.5" fill="#34D399"/>
  <rect class="eq7" x="600" y="317" width="5" height="17" rx="2.5" fill="#22D3EE"/>

  <!-- Floating Hologram Card A (Top-Left: Rust & Go) -->
  <g class="floatA">
    <rect x="500" y="36" width="132" height="36" rx="10" fill="{c['CARD2']}" stroke="#EA580C" stroke-width="1.1"/>
    <rect x="508" y="43" width="22" height="22" rx="6" fill="#EA580C"/>
    {brand_icon("rust", 512, 47, 14, "#FFFFFF")}
    <text x="537" y="52.5" class="mono" font-size="9.2" font-weight="700" fill="{c['INK']}">SYSTEMS</text>
    <text x="537" y="64" class="mono" font-size="8.4" fill="#FB923C">RUST · GO · API</text>
  </g>

  <!-- Floating Hologram Card B (Top-Right: React / UI with spinning atom!) -->
  <g class="floatB">
    <rect x="734" y="42" width="120" height="38" rx="10" fill="{c['CARD2']}" stroke="#38BDF8" stroke-width="1.1"/>
    <rect x="743" y="50" width="24" height="24" rx="6" fill="#087EA4"/>
    <g class="spinSlow">{brand_icon("react", 748, 55, 14, "#FFFFFF")}</g>
    <text x="774" y="59.5" class="mono" font-size="9.2" font-weight="700" fill="{c['INK']}">UI CRAFT</text>
    <text x="774" y="71" class="mono" font-size="8.4" fill="#38BDF8">WEB · NATIVE</text>
  </g>

  <!-- Floating Hologram Card C (Bottom-Right: AI & Agents) -->
  <g class="floatC">
    <rect x="632" y="306" width="218" height="40" rx="10" fill="{c['CARD2']}" stroke="#A855F7" stroke-width="1.1"/>
    <rect x="641" y="314" width="24" height="24" rx="6" fill="#7C3AED"/>
    <g transform="translate(646 319) scale(0.58)" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
      <path d="M12 2c.8 5 3.2 7.4 8 8.2-4.8.8-7.2 3.2-8 8.2-.8-5-3.2-7.4-8-8.2 4.8-.8 7.2-3.2 8-8.2Z"/>
    </g>
    <text x="673" y="324.5" class="mono" font-size="9.4" font-weight="700" fill="{c['INK']}">AI &amp; AGENT WORKFLOWS</text>
    <circle class="led" cx="677" cy="335.5" r="2.8" fill="#34D399"/>
    <text x="685" y="338.5" class="mono" font-size="8.6" fill="#34D399">LLMS · RAG · MCP · EVALS</text>
  </g>
</g>
<rect x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="18" stroke="{c['BORDER']}" stroke-width="1"/>
"""
    return svg_wrap(W, h, body, extra_css=css, title="penguy. — Full-Stack, AI & Systems Engineer")


# ── SECTION DIVIDERS ──────────────────────────────────────────────────────────
SECTIONS = [
    ("stack", "#38BDF8", "Tech Stack & Ecosystem", "32 TOOLS · FULL-SPECTRUM"),
    ("domains", "#A78BFA", "What I Build", "6 CORE ENGINEERING DOMAINS"),
    ("arch", "#F59E0B", "System Architecture", "ANIMATED REFERENCE BLUEPRINT"),
    ("playbook", "#34D399", "Engineering Playbook", "HOW I DESIGN & SHIP"),
    ("radar", "#FB7185", "Capability Radar & Delivery Loop", "VERTICAL-SLICE EXECUTION"),
    ("snake", "#39D353", "GitHub Activity Pulse", "LIVE CONTRIBUTION GRAPH"),
]

SEC_ICONS = {
    "stack": '<path d="M12 3 2 8l10 5 10-5-10-5Z"/><path d="m2 13 10 5 10-5"/><path d="m2 17.5 10 5 10-5"/>',
    "domains": '<rect x="3" y="3" width="7.5" height="7.5" rx="1.8"/><rect x="13.5" y="3" width="7.5" height="7.5" rx="1.8"/><rect x="13.5" y="13.5" width="7.5" height="7.5" rx="1.8"/><rect x="3" y="13.5" width="7.5" height="7.5" rx="1.8"/>',
    "arch": '<circle cx="5" cy="6" r="2.5"/><circle cx="19" cy="6" r="2.5"/><circle cx="12" cy="18" r="2.5"/><path d="M7.5 6h9M6.2 8.2l4.5 7.6M17.8 8.2l-4.5 7.6"/>',
    "playbook": '<path d="M5 3.5h10l4 4V20.5H5V3.5Z"/><path d="M15 3.5v4h4M8.5 11.5h7M8.5 15.5h5"/>',
    "radar": '<polygon points="12,2.5 20.5,7.3 20.5,16.7 12,21.5 3.5,16.7 3.5,7.3"/><circle cx="12" cy="12" r="2.5"/>',
    "snake": '<path d="M3 15c2-5 5-5 7 0s5 5 7 0 3-5 4-3"/><circle cx="20" cy="11" r="1.5"/>',
}


def build_section(key: str, accent: str, title: str, tag: str, c: dict[str, str]) -> str:
    h = 46
    body = f"""
<rect x="0.5" y="7.5" width="30" height="30" rx="8" fill="{c['CARD2']}" stroke="{c['BORDER_HI']}" stroke-width="1"/>
<g transform="translate(6.5 13.5) scale(0.75)" stroke="{accent}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{SEC_ICONS[key]}</g>
<text x="41" y="29" font-size="19.5" font-weight="750" fill="{c['INK']}" letter-spacing="-0.3">{t(title)}</text>
<text x="{W}" y="27.5" class="mono" font-size="10.2" font-weight="600" fill="{c['MUTED']}" text-anchor="end" letter-spacing="1">{t(tag)}</text>
<line x1="0" y1="45" x2="{W}" y2="45" stroke="{c['BORDER']}" stroke-width="1"/>
<rect x="0" y="44" width="52" height="2" rx="1" fill="{accent}"/>
"""
    return svg_wrap(W, h, body, title=title)


# ── 01. COLORFUL OFFICIAL-LOGO TECH STACK BENTO ───────────────────────────────
TECH_ROWS = [
    (
        "LANGUAGES",
        "#F59E0B",
        [
            ("typescript", "TypeScript", "#3178C6", "#FFFFFF"),
            ("rust", "Rust", "#C84B2F", "#FFFFFF"),
            ("go", "Go", "#0097B2", "#FFFFFF"),
            ("python", "Python", "#3776AB", "#FFD43B"),
            ("javascript", "JavaScript", "#D4A017", "#111827"),
            ("swift", "Swift", "#EA4C2B", "#FFFFFF"),
            ("dart", "Dart", "#0175C2", "#FFFFFF"),
            ("cplusplus", "C++", "#00599C", "#FFFFFF"),
        ],
    ),
    (
        "FRONTEND · NATIVE · GPU",
        "#38BDF8",
        [
            ("react", "React", "#087EA4", "#FFFFFF"),
            ("nextdotjs", "Next.js", "#1E293B", "#FFFFFF"),
            ("tailwindcss", "Tailwind CSS", "#0284C7", "#FFFFFF"),
            ("vite", "Vite", "#7C3AED", "#FDE047"),
            ("threedotjs", "Three.js", "#4F46E5", "#FFFFFF"),
            ("webassembly", "WebAssembly", "#654FF0", "#FFFFFF"),
            ("tauri", "Tauri", "#C27803", "#FFFFFF"),
            ("flutter", "Flutter", "#027DFD", "#FFFFFF"),
        ],
    ),
    (
        "BACKEND · AI · DATA",
        "#A78BFA",
        [
            ("nodedotjs", "Node.js", "#3C873A", "#FFFFFF"),
            ("nestjs", "NestJS", "#D91B42", "#FFFFFF"),
            ("fastapi", "FastAPI", "#009688", "#FFFFFF"),
            ("graphql", "GraphQL", "#D63384", "#FFFFFF"),
            ("pytorch", "PyTorch", "#E04020", "#FFFFFF"),
            ("postgresql", "PostgreSQL", "#336791", "#FFFFFF"),
            ("redis", "Redis", "#C82820", "#FFFFFF"),
            ("mongodb", "MongoDB", "#13984B", "#FFFFFF"),
        ],
    ),
    (
        "CLOUD · DEVOPS · DESIGN",
        "#34D399",
        [
            ("docker", "Docker", "#2496ED", "#FFFFFF"),
            ("kubernetes", "Kubernetes", "#326CE5", "#FFFFFF"),
            ("terraform", "Terraform", "#7B42BC", "#FFFFFF"),
            ("cloudflare", "Cloudflare", "#DF6711", "#FFFFFF"),
            ("nginx", "Nginx", "#008E36", "#FFFFFF"),
            ("linux", "Linux", "#A16207", "#FFFFFF"),
            ("git", "Git", "#E44D26", "#FFFFFF"),
            ("figma", "Figma", "#9333EA", "#FFFFFF"),
        ],
    ),
]


def build_techstack(c: dict[str, str]) -> str:
    h = 372
    inner_w = W - 44
    gap = 8.0
    css = (
        ".sheen{animation:shSweep 6.5s ease-in-out infinite}"
        "@keyframes shSweep{0%{transform:translateX(-240px)}45%,100%{transform:translateX(1020px)}}"
    )
    parts = [
        f"""<defs>
  <clipPath id="ts-clip"><rect x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="16"/></clipPath>
  <linearGradient id="glass-top" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.22"/>
    <stop offset="45%" stop-color="#FFFFFF" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="sh-grad" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
    <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.09"/>
    <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
  </linearGradient>
</defs>
<g clip-path="url(#ts-clip)">
  <rect width="{W}" height="{h}" fill="{c['CARD']}"/>
"""
    ]

    for row_idx, (cat, dot_col, items) in enumerate(TECH_ROWS):
        y_base = 20 + row_idx * 84
        if row_idx > 0:
            parts.append(
                f'<line x1="22" y1="{y_base - 11}" x2="{W - 22}" y2="{y_base - 11}" stroke="{c["BORDER"]}" stroke-width="1"/>'
            )
        parts.append(
            f'<circle cx="28" cy="{y_base + 5}" r="3.2" fill="{dot_col}"/>'
            f'<text x="39" y="{y_base + 9}" class="mono" font-size="10" font-weight="700" '
            f'fill="{c["MUTED"]}" letter-spacing="1.4">{t(cat)}</text>'
        )

        raw_weights = [len(name) * 7.0 + 36.0 for _, name, _, _ in items]
        total_gaps = gap * (len(items) - 1)
        scale = (inner_w - total_gaps) / sum(raw_weights)
        widths = [w * scale for w in raw_weights]

        cx = 22.0
        by = y_base + 21
        bh = 36
        for (slug, name, bg, icon_fill), bw in zip(items, widths):
            txt_fill = "#111827" if bg == "#D4A017" else "#FFFFFF"
            content_w = 15 + 6 + len(name) * 6.55
            ix = cx + max(8.0, (bw - content_w) / 2.0)
            parts.append(
                f'<rect x="{cx:.1f}" y="{by}" width="{bw:.1f}" height="{bh}" rx="8.5" fill="{bg}"/>'
                f'<rect x="{cx:.1f}" y="{by}" width="{bw:.1f}" height="{bh}" rx="8.5" fill="url(#glass-top)"/>'
                f'<rect x="{cx + 0.5:.1f}" y="{by + 0.5}" width="{bw - 1:.1f}" height="{bh - 1}" rx="8" '
                f'stroke="#FFFFFF" stroke-opacity="0.16" stroke-width="1"/>'
                f'{brand_icon(slug, ix, by + 10.5, 15, icon_fill)}'
                f'<text x="{ix + 21:.1f}" y="{by + 22.2}" font-size="11.3" font-weight="700" fill="{txt_fill}">{t(name)}</text>'
            )
            cx += bw + gap

    parts.append(
        f'<g class="sheen"><polygon points="0,0 140,0 60,{h} -80,{h}" fill="url(#sh-grad)"/></g>'
        f'</g>'
        f'<rect x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="16" stroke="{c["BORDER"]}" stroke-width="1"/>'
    )
    return svg_wrap(W, h, "\n".join(parts), extra_css=css, title="Tech Stack — 32 Official Brand Logos")


# ── 02. VIBRANT 3x2 BUILD DOMAINS BENTO (100% HONEST — NO FAKE PROJECTS!) ────
DOM_ICONS = {
    "spark": '<path d="M12 2.5c.8 4.8 3.2 7.2 8 8-4.8.8-7.2 3.2-8 8-.8-4.8-3.2-7.2-8-8 4.8-.8 7.2-3.2 8-8Z"/>',
    "web": '<rect x="3" y="4" width="18" height="14" rx="2.2"/><path d="M3 9h18M8 20h8M12 18v2"/>',
    "bolt": '<path d="M13 2 4.5 13h6.5l-1 9L19.5 11H13l0-9Z"/>',
    "devices": '<rect x="2.5" y="4" width="13.5" height="10.5" rx="2"/><path d="M6 18.5h6.5M9.2 14.5v4"/><rect x="16" y="9.5" width="5.5" height="10.5" rx="1.5"/>',
    "shield": '<path d="M12 2.5 4.2 5.4v5.8c0 4.9 3.3 8.5 7.8 10.1 4.5-1.6 7.8-5.2 7.8-10.1V5.4L12 2.5Z"/><path d="m8.8 12 2.2 2.2 4.4-4.6"/>',
    "cloud": '<path d="M6.5 18.5h11a4 4 0 0 0 .8-7.9A5.5 5.5 0 0 0 7.6 8.8 4.2 4.2 0 0 0 6.5 18.5Z"/>',
}

DOMAINS = [
    (
        "01",
        "AI & Agent Systems",
        "spark",
        "#6366F1",
        "#A855F7",
        ["LLM workflows embedded in real apps,", "tool calling, hybrid RAG retrieval,", "MCP servers & automated eval gates."],
        [("Python", "#3776AB"), ("PyTorch", "#E04020"), ("MCP", "#7C3AED")],
        "AI-Native",
    ),
    (
        "02",
        "Full-Stack Web Apps",
        "web",
        "#0EA5E9",
        "#6366F1",
        ["Interactive SaaS workspaces, realtime", "collaboration, sleek design systems", "& crisp, responsive web interfaces."],
        [("Next.js", "#1E293B"), ("React", "#087EA4"), ("Tailwind", "#0284C7")],
        "Web Craft",
    ),
    (
        "03",
        "Backend & Distributed",
        "bolt",
        "#EA580C",
        "#F59E0B",
        ["Scalable REST & gRPC APIs, modular", "monoliths, event-driven queues &", "well-tuned relational data layers."],
        [("Rust", "#C84B2F"), ("Go", "#0097B2"), ("NestJS", "#D91B42")],
        "Backend",
    ),
    (
        "04",
        "Desktop & Mobile",
        "devices",
        "#F43F5E",
        "#FB923C",
        ["Lightweight native desktop tooling", "in Rust + Tauri and smooth, offline-", "ready iOS & Android applications."],
        [("Tauri", "#C27803"), ("Flutter", "#027DFD"), ("SwiftUI", "#EA4C2B")],
        "Multi-Platform",
    ),
    (
        "05",
        "Security & Enterprise",
        "shield",
        "#10B981",
        "#06B6D4",
        ["Multi-tenant boundaries, OIDC SSO,", "fine-grained RBAC / ABAC permissions,", "approvals & complete audit trails."],
        [("Postgres", "#336791"), ("OIDC", "#059669"), ("RBAC", "#0891B2")],
        "Zero-Trust",
    ),
    (
        "06",
        "Cloud & DevOps",
        "cloud",
        "#8B5CF6",
        "#EC4899",
        ["Containerized stacks, Infrastructure", "as Code, strict CI/CD release gates", "& full OpenTelemetry observability."],
        [("Docker", "#2496ED"), ("K8s", "#326CE5"), ("Terraform", "#7B42BC")],
        "Infra & Ops",
    ),
]


def build_domains(c: dict[str, str], is_dark: bool) -> str:
    cw, ch, gap = 284, 212, 14
    total_h = 2 * ch + gap
    css = ".pLed{animation:pL 2.6s ease-in-out infinite}@keyframes pL{0%,100%{opacity:1}50%{opacity:.3}}"
    defs = []
    cards = []

    for i, (num, name, ic, g1, g2, lines, tags, pill) in enumerate(DOMAINS):
        x = (i % 3) * (cw + gap)
        y = (i // 3) * (ch + gap)
        gid = f"dg{i}"
        cid = f"dc{i}"
        rgid = f"dr{i}"

        defs.append(
            f'<clipPath id="{cid}"><rect x="{x + 0.5}" y="{y + 0.5}" width="{cw - 1}" height="{ch - 1}" rx="14"/></clipPath>'
            f'<linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0%" stop-color="{g1}"/><stop offset="100%" stop-color="{g2}"/></linearGradient>'
            f'<radialGradient id="{rgid}" cx="12%" cy="10%" r="65%">'
            f'<stop offset="0%" stop-color="{g1}" stop-opacity="{c["CARD_GLOW"]}"/>'
            f'<stop offset="100%" stop-color="{g1}" stop-opacity="0"/></radialGradient>'
        )

        tag_svg = []
        tx = x + 18.0
        ty = y + 140
        for lbl, tcol in tags:
            tw = round(len(lbl) * 6.3 + 18)
            tag_svg.append(
                f'<rect x="{tx:.1f}" y="{ty}" width="{tw}" height="21" rx="5.5" fill="{tcol}" opacity="{0.92 if is_dark else 0.90}"/>'
                f'<text x="{tx + tw / 2:.1f}" y="{ty + 14.2}" font-size="10.2" font-weight="700" '
                f'fill="#FFFFFF" text-anchor="middle">{t(lbl)}</text>'
            )
            tx += tw + 6

        desc_svg = "".join(
            f'<text x="{x + 18}" y="{y + 84 + li * 17.5}" font-size="12" fill="{c["INK2"]}">{t(ln)}</text>'
            for li, ln in enumerate(lines)
        )

        cards.append(
            f'<g clip-path="url(#{cid})">'
            f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="{c["CARD"]}"/>'
            f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" fill="url(#{rgid})"/>'
            f'<rect x="{x}" y="{y}" width="{cw}" height="2.4" fill="url(#{gid})"/>'
            f'<rect x="{x + 18}" y="{y + 20}" width="34" height="34" rx="9" fill="url(#{gid})"/>'
            f'<g transform="translate({x + 25.5} {y + 27.5}) scale(0.78)" stroke="#FFFFFF" stroke-width="2.1" '
            f'stroke-linecap="round" stroke-linejoin="round">{DOM_ICONS[ic]}</g>'
            f'<text x="{x + 62}" y="{y + 42.5}" font-size="15.5" font-weight="750" fill="{c["INK"]}">{t(name)}</text>'
            f'{desc_svg}'
            f'{"".join(tag_svg)}'
            f'<line x1="{x + 18}" y1="{y + 173}" x2="{x + cw - 18}" y2="{y + 173}" stroke="{c["BORDER"]}" stroke-width="1"/>'
            f'<text x="{x + 18}" y="{y + 195}" class="mono" font-size="10" font-weight="700" fill="{c["FAINT"]}">DOMAIN {num}</text>'
            f'<circle class="pLed" cx="{x + cw - 18 - len(pill) * 6.3 - 9:.1f}" cy="{y + 191.5}" r="3" fill="{g1}"/>'
            f'<text x="{x + cw - 18}" y="{y + 195}" class="mono" font-size="10" font-weight="600" fill="{c["MUTED"]}" text-anchor="end">{t(pill)}</text>'
            f'</g>'
            f'<rect x="{x + 0.5}" y="{y + 0.5}" width="{cw - 1}" height="{ch - 1}" rx="14" stroke="{c["BORDER"]}" stroke-width="1"/>'
        )

    body = f"<defs>{''.join(defs)}</defs>\n{''.join(cards)}"
    return svg_wrap(W, total_h, body, extra_css=css, title="What I Build — 6 Core Engineering Domains")


# ── 03. ANIMATED MULTI-COLOR SYSTEM ARCHITECTURE TOPOLOGY ─────────────────────
ARCH_COLS = [
    (
        "01 // SURFACES",
        "#38BDF8",
        [
            ("react", "#38BDF8", "Web Interfaces", "Next.js · Edge SSR"),
            ("tauri", "#F59E0B", "Native Desktop", "Tauri v2 · Rust"),
            ("flutter", "#027DFD", "Mobile Clients", "SwiftUI · Flutter"),
        ],
    ),
    (
        "02 // EDGE & TRUST",
        "#A78BFA",
        [
            ("cloudflare", "#F97316", "Identity & Auth", "OIDC · Passkeys"),
            ("nginx", "#22C55E", "API & Realtime", "Gateway · WS Sync"),
            ("opentelemetry", "#A78BFA", "Access & Audit", "RBAC · Audit Logs"),
        ],
    ),
    (
        "03 // CORE & AI",
        "#F59E0B",
        [
            ("rust", "#EA580C", "Backend Cores", "Rust · Go · NestJS"),
            ("pytorch", "#EC4899", "AI & Agents", "Tools · MCP · Guard"),
            ("python", "#3B82F6", "RAG & Evals", "Retrieval · Tests"),
        ],
    ),
    (
        "04 // DATA & OPS",
        "#34D399",
        [
            ("postgresql", "#38BDF8", "SQL & Vectors", "Postgres · pgvector"),
            ("redis", "#EF4444", "Cache & Queues", "Redis · Workers"),
            ("kubernetes", "#326CE5", "Cloud & OTel", "Docker · K8s · CI"),
        ],
    ),
]


def build_architecture(c: dict[str, str]) -> str:
    h = 348
    col_w, col_gap, start_x = 186, 28, 26
    node_h, node_gap, top_y = 58, 14, 78

    css = (
        ".pktA{stroke-dasharray:12 52;animation:fP 2.0s linear infinite}"
        ".pktB{stroke-dasharray:10 60;animation:fP 2.6s linear infinite}"
        ".pktC{stroke-dasharray:14 48;animation:fP 2.3s linear infinite}"
        "@keyframes fP{from{stroke-dashoffset:70}to{stroke-dashoffset:0}}"
        ".ringPulse{animation:rp 2.8s ease-in-out infinite}"
        "@keyframes rp{0%,100%{stroke-opacity:.85}50%{stroke-opacity:.25}}"
    )

    parts = [
        f"""<defs>
  <clipPath id="ar-clip"><rect x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="16"/></clipPath>
  <pattern id="ar-grid" width="22" height="22" patternUnits="userSpaceOnUse">
    <circle cx="1.2" cy="1.2" r="0.95" fill="{c['GRID']}"/>
  </pattern>
</defs>
<g clip-path="url(#ar-clip)">
  <rect width="{W}" height="{h}" fill="{c['CARD']}"/>
  <rect width="{W}" height="{h}" fill="url(#ar-grid)"/>
  <rect x="0" y="0" width="{W}" height="44" fill="{c['CARD2']}" opacity="0.85"/>
  <line x1="0" y1="44.5" x2="{W}" y2="44.5" stroke="{c['BORDER']}" stroke-width="1"/>
  <circle cx="24" cy="22" r="3.5" fill="#38BDF8"/>
  <circle cx="35" cy="22" r="3.5" fill="#A78BFA"/>
  <circle cx="46" cy="22" r="3.5" fill="#F59E0B"/>
  <text x="60" y="26" class="mono" font-size="10.4" font-weight="700" fill="{c['INK2']}" letter-spacing="1.3">REFERENCE ARCHITECTURE // FULL-STACK AI SYSTEM BLUEPRINT</text>
  <text x="{W - 24}" y="26" class="mono" font-size="10" fill="{c['EMERALD']}" text-anchor="end">● END-TO-END FLOW</text>
"""
    ]

    bus_ys = [top_y + i * (node_h + node_gap) + node_h / 2 for i in range(3)]
    pkt_colors = ["#38BDF8", "#A78BFA", "#F59E0B"]
    pkt_classes = ["pktA", "pktB", "pktC"]

    for col_idx in range(3):
        x1 = start_x + col_idx * (col_w + col_gap) + col_w
        x2 = x1 + col_gap
        xm = (x1 + x2) / 2
        parts.append(
            f'<line x1="{xm:.1f}" y1="{bus_ys[0]:.1f}" x2="{xm:.1f}" y2="{bus_ys[2]:.1f}" '
            f'stroke="{c["BORDER_HI"]}" stroke-width="1.3"/>'
        )
        for r, by in enumerate(bus_ys):
            pcol = pkt_colors[(col_idx + r) % 3]
            pcls = pkt_classes[(col_idx + r) % 3]
            parts.append(
                f'<line x1="{x1}" y1="{by:.1f}" x2="{x2}" y2="{by:.1f}" stroke="{c["BORDER_HI"]}" stroke-width="1.4"/>'
                f'<line class="{pcls}" x1="{x1}" y1="{by:.1f}" x2="{x2}" y2="{by:.1f}" stroke="{pcol}" stroke-width="2.4" stroke-linecap="round"/>'
                f'<path d="M{x2 - 5} {by - 3.3:.1f} L{x2 - 1} {by:.1f} L{x2 - 5} {by + 3.3:.1f}" stroke="{pcol}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<circle cx="{xm:.1f}" cy="{by:.1f}" r="2.4" fill="{pcol}"/>'
            )

    for col_idx, (col_title, col_accent, nodes) in enumerate(ARCH_COLS):
        cx = start_x + col_idx * (col_w + col_gap)
        parts.append(
            f'<text x="{cx + 2}" y="66" class="mono" font-size="10" font-weight="700" '
            f'fill="{col_accent}" letter-spacing="1.2">{t(col_title)}</text>'
        )
        for r, (slug, icol, name, sub) in enumerate(nodes):
            ny = top_y + r * (node_h + node_gap)
            is_hi = (col_idx == 2 and r == 1) or (col_idx == 1 and r == 1)
            bd = col_accent if is_hi else c["BORDER_HI"]
            cls = ' class="ringPulse"' if is_hi else ""
            parts.append(
                f'<rect{cls} x="{cx + 0.5}" y="{ny + 0.5}" width="{col_w - 1}" height="{node_h - 1}" rx="10" '
                f'fill="{c["CARD2"]}" stroke="{bd}" stroke-width="{1.3 if is_hi else 1}"/>'
                f'<rect x="{cx + 10}" y="{ny + 15}" width="28" height="28" rx="7" fill="{icol}" opacity="0.16"/>'
                f'{brand_icon(slug, cx + 16.5, ny + 21.5, 15, icol)}'
                f'<text x="{cx + 46}" y="{ny + 26}" font-size="12.4" font-weight="700" fill="{c["INK"]}">{t(name)}</text>'
                f'<text x="{cx + 46}" y="{ny + 43}" class="mono" font-size="9.2" fill="{c["MUTED"]}">{t(sub)}</text>'
            )

    ly = h - 38
    parts.append(
        f'<line x1="26" y1="{ly}" x2="{W - 26}" y2="{ly}" stroke="{c["BORDER"]}" stroke-width="1"/>'
        f'<line x1="26" y1="{ly + 20}" x2="46" y2="{ly + 20}" stroke="#38BDF8" stroke-width="2.4" stroke-linecap="round"/>'
        f'<text x="54" y="{ly + 23.5}" class="mono" font-size="9.6" fill="{c["MUTED"]}">CLIENT / REALTIME</text>'
        f'<line x1="204" y1="{ly + 20}" x2="224" y2="{ly + 20}" stroke="#A78BFA" stroke-width="2.4" stroke-linecap="round"/>'
        f'<text x="232" y="{ly + 23.5}" class="mono" font-size="9.6" fill="{c["MUTED"]}">AGENTIC TOOL BUS</text>'
        f'<line x1="382" y1="{ly + 20}" x2="402" y2="{ly + 20}" stroke="#F59E0B" stroke-width="2.4" stroke-linecap="round"/>'
        f'<text x="410" y="{ly + 23.5}" class="mono" font-size="9.6" fill="{c["MUTED"]}">ASYNC EVENT STREAM</text>'
        f'<text x="{W - 26}" y="{ly + 23.5}" class="mono" font-size="9.6" fill="{c["EMERALD"]}" text-anchor="end">● OBSERVABLE BY DESIGN</text>'
        f'</g>'
        f'<rect x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="16" stroke="{c["BORDER"]}" stroke-width="1"/>'
    )
    return svg_wrap(W, h, "\n".join(parts), extra_css=css, title="System Architecture Blueprint")


# ── 04. ENGINEERING PLAYBOOK BENTO (HONEST PRINCIPLES — NO FAKE ARTICLES!) ───
PLAYBOOK = [
    ("rust", "#EA580C", "ARCHITECTURE", "Start with clean domain boundaries & modular monoliths — split services only when scale demands it.", "01"),
    ("pytorch", "#A855F7", "AI WORKFLOWS", "Treat prompts, retrieval & agents like production code: typed schemas, sandboxes & real evals.", "02"),
    ("react", "#0EA5E9", "UI & MOTION", "Smooth responsiveness, thoughtful typography, dark/light harmony & keyboard ergonomics by default.", "03"),
    ("go", "#10B981", "SECURITY", "Multi-tenant isolation, least-privilege permissions, secret hygiene & auditability from commit one.", "04"),
    ("docker", "#F59E0B", "DELIVERY", "Small reversible slices, tests that can genuinely fail, container parity & full production logs.", "05"),
]


def build_playbook(c: dict[str, str]) -> str:
    row_h = 48
    h = 20 + len(PLAYBOOK) * row_h
    parts = [
        f'<rect x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="16" fill="{c["CARD"]}" stroke="{c["BORDER"]}" stroke-width="1"/>'
    ]
    for i, (slug, col, cat, text_line, idx) in enumerate(PLAYBOOK):
        y = 10 + i * row_h
        if i > 0:
            parts.append(
                f'<line x1="22" y1="{y}" x2="{W - 22}" y2="{y}" stroke="{c["BORDER"]}" stroke-width="1"/>'
            )
        cat_w = 104
        parts.append(
            f'<rect x="22" y="{y + 10}" width="28" height="28" rx="7" fill="{col}" opacity="0.16"/>'
            f'{brand_icon(slug, 28.5, y + 16.5, 15, col)}'
            f'<rect x="60" y="{y + 14}" width="{cat_w}" height="20" rx="5" fill="{col}" opacity="0.16"/>'
            f'<text x="{60 + cat_w / 2:.1f}" y="{y + 27.5}" class="mono" font-size="9.2" font-weight="700" '
            f'fill="{col}" text-anchor="middle">{t(cat)}</text>'
            f'<text x="178" y="{y + 28.5}" font-size="12.6" font-weight="550" fill="{c["INK"]}">{t(text_line)}</text>'
            f'<text x="{W - 24}" y="{y + 28}" class="mono" font-size="10.5" font-weight="700" fill="{c["FAINT"]}" text-anchor="end">{idx}</text>'
        )
    return svg_wrap(W, h, "\n".join(parts), title="Engineering Playbook")


# ── 05. ANIMATED CAPABILITY RADAR & ORBITAL DELIVERY LOOP (ZERO FAKE STATS!) ─
def build_radar_and_loop(c: dict[str, str], is_dark: bool) -> str:
    h = 296
    cw = 433
    gap = 14
    rx0 = cw + gap

    css = (
        ".sweep{animation:rSpin 7.5s linear infinite;transform-origin:216px 160px}"
        "@keyframes rSpin{from{transform:rotate(0deg)}to{transform:rotate(360deg)}}"
        ".polyPulse{animation:pp 3.4s ease-in-out infinite}"
        "@keyframes pp{0%,100%{fill-opacity:.26}50%{fill-opacity:.42}}"
        ".orbitSpin{animation:oSpin 12s linear infinite;transform-origin:663px 162px}"
        "@keyframes oSpin{from{transform:rotate(0deg)}to{transform:rotate(360deg)}}"
        ".orbitRev{animation:oRev 16s linear infinite;transform-origin:663px 162px}"
        "@keyframes oRev{from{transform:rotate(360deg)}to{transform:rotate(0deg)}}"
        ".vBlink{animation:vb 2.4s ease-in-out infinite}"
        "@keyframes vb{0%,100%{opacity:1}50%{opacity:.35}}"
    )

    # Left Card: Hexagonal Engineering Capability Radar (centered at 216, 160)
    cx, cy = 216.0, 160.0
    max_r = 82.0
    axes = [
        ("Backend & APIs", -90, 0.94, "#EA580C"),
        ("Applied AI", -30, 0.90, "#A855F7"),
        ("Frontend & UX", 30, 0.92, "#38BDF8"),
        ("Native & Mobile", 90, 0.84, "#F43F5E"),
        ("Security & Auth", 150, 0.88, "#10B981"),
        ("Cloud & DevOps", 210, 0.86, "#F59E0B"),
    ]

    rings_svg = []
    for frac in (0.33, 0.66, 1.0):
        r = max_r * frac
        pts = " ".join(
            f"{cx + r * math.cos(math.radians(a)):.1f},{cy + r * math.sin(math.radians(a)):.1f}"
            for _, a, _, _ in axes
        )
        rings_svg.append(
            f'<polygon points="{pts}" stroke="{c["BORDER_HI"]}" stroke-width="1" '
            f'stroke-dasharray="{"none" if frac == 1.0 else "3 4"}" opacity="{0.8 if frac == 1.0 else 0.55}"/>'
        )

    spokes_svg = []
    poly_pts = []
    nodes_svg = []
    labels_svg = []
    for label, deg, val, col in axes:
        rad = math.radians(deg)
        ox, oy = cx + max_r * math.cos(rad), cy + max_r * math.sin(rad)
        spokes_svg.append(f'<line x1="{cx}" y1="{cy}" x2="{ox:.1f}" y2="{oy:.1f}" stroke="{c["BORDER"]}" stroke-width="1"/>')
        vx, vy = cx + max_r * val * math.cos(rad), cy + max_r * val * math.sin(rad)
        poly_pts.append(f"{vx:.1f},{vy:.1f}")
        nodes_svg.append(
            f'<circle cx="{vx:.1f}" cy="{vy:.1f}" r="5.5" fill="{col}" opacity="0.24"/>'
            f'<circle class="vBlink" cx="{vx:.1f}" cy="{vy:.1f}" r="3.4" fill="{col}"/>'
        )
        # Label placement outside hexagon
        lx = cx + (max_r + 22) * math.cos(rad)
        ly = cy + (max_r + 20) * math.sin(rad)
        anchor = "middle"
        if deg in (-30, 30):
            anchor = "start"
            lx -= 4
        elif deg in (150, 210):
            anchor = "end"
            lx += 4
        if deg == -90:
            ly += 4
        elif deg == 90:
            ly += 6
        else:
            ly += 3
        labels_svg.append(
            f'<text x="{lx:.1f}" y="{ly:.1f}" class="mono" font-size="9.6" font-weight="650" '
            f'fill="{c["INK2"]}" text-anchor="{anchor}">{t(label)}</text>'
        )

    # Radar sweep wedge (50-degree sector)
    sw_r = max_r
    sx1, sy1 = cx + sw_r * math.cos(math.radians(-90)), cy + sw_r * math.sin(math.radians(-90))
    sx2, sy2 = cx + sw_r * math.cos(math.radians(-40)), cy + sw_r * math.sin(math.radians(-40))
    sweep_path = f"M{cx} {cy} L{sx1:.1f} {sy1:.1f} A{sw_r} {sw_r} 0 0 1 {sx2:.1f} {sy2:.1f} Z"

    # Right Card: Animated Orbital End-to-End Delivery Loop (centered at 663, 162)
    ocx, ocy = rx0 + cw / 2.0, 162.0  # 663.5, 162.0
    orad = 84.0
    stages = [
        ("01", "DISCOVER", -90, "#38BDF8"),
        ("02", "ARCHITECT", -30, "#A78BFA"),
        ("03", "BUILD", 30, "#F59E0B"),
        ("04", "VERIFY", 90, "#34D399"),
        ("05", "SHIP", 150, "#FB7185"),
        ("06", "OBSERVE", 210, "#60A5FA"),
    ]
    stage_svg = []
    for num, lbl, deg, col in stages:
        rad = math.radians(deg)
        sx, sy = ocx + orad * math.cos(rad), ocy + orad * math.sin(rad)
        bw = round(len(lbl) * 6.0 + 34)
        bx, by = sx - bw / 2, sy - 13
        stage_svg.append(
            f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw}" height="26" rx="13" '
            f'fill="{c["CARD2"]}" stroke="{col}" stroke-width="1.2"/>'
            f'<circle cx="{bx + 12:.1f}" cy="{sy:.1f}" r="3.2" fill="{col}"/>'
            f'<text x="{bx + 21:.1f}" y="{sy + 3.4:.1f}" class="mono" font-size="9.4" '
            f'font-weight="700" fill="{c["INK"]}">{t(lbl)}</text>'
        )

    body = f"""
<defs>
  <linearGradient id="rad-fill" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#38BDF8"/>
    <stop offset="50%" stop-color="#A855F7"/>
    <stop offset="100%" stop-color="#F59E0B"/>
  </linearGradient>
  <linearGradient id="sweep-grad" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.32"/>
    <stop offset="100%" stop-color="#38BDF8" stop-opacity="0.02"/>
  </linearGradient>
  <linearGradient id="orb-grad" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#38BDF8"/>
    <stop offset="50%" stop-color="#A855F7"/>
    <stop offset="100%" stop-color="#34D399"/>
  </linearGradient>
</defs>

<!-- LEFT CARD: Animated Capability Radar -->
<rect x="0.5" y="0.5" width="{cw - 1}" height="{h - 1}" rx="16" fill="{c['CARD']}" stroke="{c['BORDER']}" stroke-width="1"/>
<text x="20" y="28" class="mono" font-size="10.4" font-weight="700" fill="{c['MUTED']}" letter-spacing="1.2">FULL-STACK CAPABILITY RADAR</text>
<circle class="vBlink" cx="{cw - 82}" cy="24.5" r="3" fill="#38BDF8"/>
<text x="{cw - 20}" y="28" class="mono" font-size="9.5" font-weight="700" fill="#38BDF8" text-anchor="end">SCANNING</text>
<line x1="20" y1="39" x2="{cw - 20}" y2="39" stroke="{c['BORDER']}" stroke-width="1"/>

{''.join(rings_svg)}
{''.join(spokes_svg)}
<g class="sweep"><path d="{sweep_path}" fill="url(#sweep-grad)"/></g>
<polygon class="polyPulse" points="{' '.join(poly_pts)}" fill="url(#rad-fill)" stroke="url(#rad-fill)" stroke-width="2" stroke-linejoin="round"/>
{''.join(nodes_svg)}
<circle cx="{cx}" cy="{cy}" r="3" fill="{c['INK']}"/>
{''.join(labels_svg)}

<!-- RIGHT CARD: Animated Orbital Delivery Loop -->
<rect x="{rx0 + 0.5}" y="0.5" width="{cw - 1}" height="{h - 1}" rx="16" fill="{c['CARD']}" stroke="{c['BORDER']}" stroke-width="1"/>
<text x="{rx0 + 20}" y="28" class="mono" font-size="10.4" font-weight="700" fill="{c['MUTED']}" letter-spacing="1.2">END-TO-END DELIVERY LOOP</text>
<circle class="vBlink" cx="{W - 76}" cy="24.5" r="3" fill="#34D399"/>
<text x="{W - 20}" y="28" class="mono" font-size="9.5" font-weight="700" fill="#34D399" text-anchor="end">ITERATE</text>
<line x1="{rx0 + 20}" y1="39" x2="{W - 20}" y2="39" stroke="{c['BORDER']}" stroke-width="1"/>

<!-- Outer dashed orbit & glowing animated runners -->
<circle cx="{ocx:.1f}" cy="{ocy:.1f}" r="{orad}" stroke="{c['BORDER_HI']}" stroke-width="1.4" stroke-dasharray="4 6"/>
<circle cx="{ocx:.1f}" cy="{ocy:.1f}" r="50" stroke="{c['BORDER']}" stroke-width="1"/>

<g class="orbitSpin">
  <circle cx="{ocx:.1f}" cy="{ocy:.1f}" r="{orad}" stroke="url(#orb-grad)" stroke-width="2.4" stroke-dasharray="48 480" stroke-linecap="round"/>
  <circle cx="{ocx:.1f}" cy="{ocy - orad:.1f}" r="4.2" fill="#38BDF8"/>
</g>
<g class="orbitRev">
  <circle cx="{ocx:.1f}" cy="{ocy:.1f}" r="50" stroke="#A78BFA" stroke-width="1.8" stroke-dasharray="28 286" stroke-linecap="round" opacity="0.8"/>
  <circle cx="{ocx + 50:.1f}" cy="{ocy:.1f}" r="3" fill="#F59E0B"/>
</g>

<!-- Center monogram hub -->
<circle cx="{ocx:.1f}" cy="{ocy:.1f}" r="31" fill="{c['CARD2']}" stroke="{c['BORDER_HI']}" stroke-width="1.2"/>
<text x="{ocx:.1f}" y="{ocy + 2:.1f}" font-size="16" font-weight="800" fill="{c['INK']}" text-anchor="middle">p<tspan fill="#F59E0B">.</tspan></text>
<text x="{ocx:.1f}" y="{ocy + 16:.1f}" class="mono" font-size="7.6" font-weight="600" fill="{c['MUTED']}" text-anchor="middle">0 → 1</text>

<!-- 6 Orbital Stage Pills -->
{''.join(stage_svg)}
"""
    return svg_wrap(W, h, body, extra_css=css, title="Full-Stack Capability Radar & Delivery Loop")


# ── BESPOKE COLORFUL OFFICIAL-ICON CTA PILLS ──────────────────────────────────
CTA_SPECS = [
    ("cta-email", "MAIL", "duycaduoc0704@gmail.com", "#F59E0B", "mail"),
    ("cta-github", "GITHUB", "@kdy74 ↗", "#38BDF8", "git"),
    ("cta-repos", "REPOS", "Explore Code ↗", "#A78BFA", "folder"),
    ("cta-loc", "BASED", "Hanoi, VN · UTC+7", "#34D399", "pin"),
]


def build_cta_pill(label: str, sub: str, accent: str, icon_key: str, c: dict[str, str], is_dark: bool) -> str:
    lbl_w = round(len(label) * 6.5)
    sub_w = round(len(sub) * 6.1)
    div_x = 34 + lbl_w + 9
    pw = div_x + 10 + sub_w + 13
    ph = 32
    bg = c["CARD2"]
    bd = c["BORDER_HI"]

    if icon_key == "mail":
        ic = (
            f'<g transform="translate(10 9.5) scale(0.56)" stroke="{accent}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">'
            f'<rect x="2" y="4" width="20" height="16" rx="2.5"/><path d="m2 6 10 7 10-7"/></g>'
        )
    elif icon_key == "pin":
        ic = (
            f'<g transform="translate(10 9) scale(0.58)" stroke="{accent}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M12 21s7-5.7 7-11a7 7 0 1 0-14 0c0 5.3 7 11 7 11Z"/><circle cx="12" cy="10" r="2.5"/></g>'
        )
    elif icon_key == "git":
        ic = brand_icon("git", 10.5, 9.5, 13, accent)
    else:
        ic = (
            f'<g transform="translate(10 9) scale(0.58)" stroke="{accent}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="M4 6a2 2 0 0 1 2-2h4l2 2h6a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V6Z"/></g>'
        )

    body = f"""
<rect x="0.5" y="0.5" width="{pw - 1}" height="{ph - 1}" rx="8.5" fill="{bg}" stroke="{bd}" stroke-width="1"/>
<rect x="6" y="6" width="20" height="20" rx="5.5" fill="{accent}" opacity="{0.18 if is_dark else 0.14}"/>
{ic}
<text x="33" y="19.6" class="mono" font-size="9.8" font-weight="700" fill="{accent}" letter-spacing="0.6">{t(label)}</text>
<line x1="{div_x}" y1="8.5" x2="{div_x}" y2="{ph - 8.5}" stroke="{c['BORDER_HI']}" stroke-width="1"/>
<text x="{div_x + 9}" y="19.6" class="mono" font-size="9.9" font-weight="500" fill="{c['INK']}">{t(sub)}</text>
"""
    return svg_wrap(pw, ph, body, title=f"{label} — {sub}")


# ── 06. ANIMATED AURORA HORIZON FOOTER ────────────────────────────────────────
def build_footer(c: dict[str, str]) -> str:
    h = 154
    css = (
        ".wave1{animation:wMove1 9s linear infinite}"
        ".wave2{animation:wMove2 13s linear infinite}"
        "@keyframes wMove1{from{transform:translateX(0)}to{transform:translateX(-440px)}}"
        "@keyframes wMove2{from{transform:translateX(-440px)}to{transform:translateX(0)}}"
        ".stTw{animation:stT 3.2s ease-in-out infinite}"
        "@keyframes stT{0%,100%{opacity:.85}50%{opacity:.2}}"
    )
    w1_path = (
        "M0 116 Q110 92 220 116 T440 116 T660 116 T880 116 T1100 116 T1320 116 L1320 160 L0 160 Z"
    )
    w2_path = (
        "M0 124 Q110 144 220 124 T440 124 T660 124 T880 124 T1100 124 T1320 124 L1320 160 L0 160 Z"
    )

    body = f"""
<defs>
  <clipPath id="ft-clip"><rect x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="16"/></clipPath>
  <linearGradient id="ft-w1" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.24"/>
    <stop offset="50%" stop-color="#A855F7" stop-opacity="0.26"/>
    <stop offset="100%" stop-color="#38BDF8" stop-opacity="0.24"/>
  </linearGradient>
  <linearGradient id="ft-w2" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0%" stop-color="#F59E0B" stop-opacity="0.18"/>
    <stop offset="50%" stop-color="#34D399" stop-opacity="0.22"/>
    <stop offset="100%" stop-color="#F59E0B" stop-opacity="0.18"/>
  </linearGradient>
  <linearGradient id="ft-top" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0%" stop-color="#38BDF8"/>
    <stop offset="50%" stop-color="#A855F7"/>
    <stop offset="100%" stop-color="#F59E0B"/>
  </linearGradient>
</defs>
<g clip-path="url(#ft-clip)">
  <rect width="{W}" height="{h}" fill="{c['CARD']}"/>
  <rect x="0" y="0" width="{W}" height="2.4" fill="url(#ft-top)"/>

  <circle class="stTw" cx="48" cy="34" r="2.2" fill="#38BDF8"/>
  <circle class="stTw" cx="832" cy="36" r="2.2" fill="#A78BFA"/>
  <circle class="stTw" cx="86" cy="76" r="1.8" fill="#F59E0B"/>
  <circle class="stTw" cx="792" cy="78" r="1.8" fill="#34D399"/>

  <path class="wave1" d="{w1_path}" fill="url(#ft-w1)"/>
  <path class="wave2" d="{w2_path}" fill="url(#ft-w2)"/>

  <text x="{W / 2:.0f}" y="54" class="serif" font-size="20.5" font-style="italic" fill="{c['INK']}" text-anchor="middle">"Build systems that last. Craft interfaces people enjoy using."</text>
  <text x="{W / 2:.0f}" y="86" class="mono" font-size="11" font-weight="600" fill="{c['MUTED']}" text-anchor="middle" letter-spacing="1.4">PENGUY<tspan fill="#F59E0B">.</tspan>   //   @KDY74   ·   HANOI, VIETNAM (UTC+7)   ·   FULL-STACK · AI · SYSTEMS</text>
</g>
<rect x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="16" stroke="{c['BORDER']}" stroke-width="1"/>
"""
    return svg_wrap(W, h, body, extra_css=css, title="penguy. — Animated Horizon Colophon")


# ── BUILD & CACHE-BUST PIPELINE ───────────────────────────────────────────────
def write_svg(name: str, content: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(content, encoding="utf-8")


def bust_cache(readme_text: str) -> str:
    names: dict[str, str] = {}
    for f in sorted(OUT.glob("*.svg")):
        digest = hashlib.sha1(f.read_bytes()).hexdigest()[:10]
        target = OUT / f"{f.stem}.{digest}.svg"
        f.rename(target)
        names[f.stem] = target.name
    return re.sub(
        r"assets/generated/([\w-]+?)(?:\.[0-9a-f]{10})?\.svg(?:\?v=\w+)?",
        lambda m: f"assets/generated/{names.get(m.group(1), m.group(1) + '.svg')}",
        readme_text,
    )


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("*.svg"):
        old.unlink()

    for theme_name, palette in THEMES.items():
        is_dark = theme_name == "dark"
        w = lambda base, content: write_svg(f"{base}-{theme_name}.svg", content)  # noqa: E731
        w("hero", build_hero(palette, is_dark))
        for i, (key, accent, title, tag) in enumerate(SECTIONS, start=1):
            w(f"section-{i}", build_section(key, accent, title, tag, palette))
        w("techstack", build_techstack(palette))
        w("domains", build_domains(palette, is_dark))
        w("architecture", build_architecture(palette))
        w("playbook", build_playbook(palette))
        w("radar", build_radar_and_loop(palette, is_dark))
        for slug, lbl, sub, acc, ik in CTA_SPECS:
            w(slug, build_cta_pill(lbl, sub, acc, ik, palette, is_dark))
        w("footer", build_footer(palette))

    readme = ROOT / "README.md"
    if readme.exists():
        readme.write_text(bust_cache(readme.read_text(encoding="utf-8")), encoding="utf-8")


if __name__ == "__main__":
    main()
