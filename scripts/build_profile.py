#!/usr/bin/env python3
"""Generate animated dual-theme Bento & illustrated SVG artwork for the kdy74 GitHub profile.

Uses bundled official Simple Icons vector paths (scripts/brand_icons.json).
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
        HEAT0="#161B22",
        HEAT1="#0E4429",
        HEAT2="#006D32",
        HEAT3="#26A641",
        HEAT4="#39D353",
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
        HEAT0="#EBEDF0",
        HEAT1="#9BE9A8",
        HEAT2="#40C463",
        HEAT3="#30A14E",
        HEAT4="#216E39",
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

    # Syntax highlighted code lines inside the ultrawide IDE display
    # Each line: (y_offset, [(width, color), ...])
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
        # line number
        code_svg.append(
            f'<text x="584" y="{cy + 4.5}" class="mono" font-size="7.5" fill="#475569" text-anchor="end">{idx + 1:02d}</text>'
        )
        for sw, col in segs:
            if col != "none":
                code_svg.append(
                    f'<rect{cls} x="{cx}" y="{cy}" width="{sw}" height="5.5" rx="2.7" fill="{col}" opacity="0.9"/>'
                )
            cx += sw + 5

    # Bottom-left colorful capability pills
    hero_pills = [
        ("rust", "Rust Systems", "#EA580C", "#2A160D" if is_dark else "#FFF1EB", "#7C2D12" if is_dark else "#FDBA74"),
        ("pytorch", "AI & Agents", "#A855F7", "#211432" if is_dark else "#F5F0FF", "#581C87" if is_dark else "#D8B4FE"),
        ("react", "120fps GPU", "#0EA5E9", "#0D2233" if is_dark else "#EFF8FF", "#0C4A6E" if is_dark else "#7DD3FC"),
        ("kubernetes", "Zero-Trust", "#10B981", "#0C261E" if is_dark else "#ECFDF5", "#065F46" if is_dark else "#6EE7B7"),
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

    # Name gradient colors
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
  <rect x="34" y="26" width="282" height="26" rx="13" fill="{c['OK_BG']}" stroke="{c['OK_BD']}" stroke-width="1"/>
  <circle class="led" cx="49" cy="39" r="3.6" fill="{c['OK']}"/>
  <text x="61" y="42.5" class="mono" font-size="10" font-weight="700" fill="{c['OK']}" letter-spacing="0.8">ONLINE · HANOI, VN · OPEN TO BUILD</text>

  <!-- Eyebrow + Vibrant Tri-Dot Accent -->
  <text x="34" y="84" class="mono" font-size="11" font-weight="700" fill="{c['MUTED']}" letter-spacing="2">HEY THERE, I'M</text>
  <circle cx="176" cy="80" r="4" fill="#F97316"/>
  <circle cx="188" cy="80" r="4" fill="#38BDF8"/>
  <circle cx="200" cy="80" r="4" fill="#22C55E"/>

  <!-- Hero Name -->
  <text x="31" y="148" font-size="68" font-weight="850" fill="url(#name-grad)" letter-spacing="-3">penguy<tspan fill="#F59E0B">.</tspan></text>
  <text x="34" y="180" font-size="18.5" font-weight="700" fill="{c['INK']}">Principal Systems, AI &amp; Product Engineer</text>
  <text x="34" y="206" font-size="13.5" fill="{c['INK2']}">Architecting distributed Rust/Go cores, autonomous multi-agent AI,</text>
  <text x="34" y="226" font-size="13.5" fill="{c['INK2']}">and tactile 120fps interfaces across web, desktop &amp; mobile.</text>

  <!-- Animated Live Terminal Bar -->
  <rect x="34" y="252" width="440" height="40" rx="10" fill="{c['CODE_BG']}" stroke="{c['BORDER_HI']}" stroke-width="1"/>
  <circle cx="50" cy="272" r="3.5" fill="#FF5F56"/>
  <circle cx="62" cy="272" r="3.5" fill="#FFBD2E"/>
  <circle cx="74" cy="272" r="3.5" fill="#27C93F"/>
  <text x="90" y="276" class="mono" font-size="11.2" font-weight="600" fill="#34D399">$</text>
  <text x="103" y="276" class="mono" font-size="11.2" fill="#E2E8F0">ship --stack=<tspan fill="#38BDF8">"rust · ts · ai · webgpu"</tspan> --0→1</text>
  <rect class="cursor" x="454" y="264" width="7.5" height="15" rx="1.5" fill="#38BDF8"/>

  <!-- Bottom-left 4 capability logo pills -->
  {''.join(pill_svg)}

  <!-- ═══ RIGHT SIDE: BESPOKE ANIMATED WORKSTATION ILLUSTRATION ═══ -->

  <!-- Soft orbital halo rings behind monitor -->
  <circle cx="678" cy="182" r="144" stroke="{c['BORDER_HI']}" stroke-width="1" stroke-dasharray="4 7" opacity="0.55"/>
  <circle cx="678" cy="182" r="110" stroke="{c['CYAN']}" stroke-width="0.9" stroke-dasharray="2 8" opacity="0.32"/>

  <!-- Twinkling vector sparkles (outer translate + inner CSS scale so position never snaps) -->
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
  <rect x="586" y="90" width="94" height="14" rx="4" fill="#162032"/>
  <text x="594" y="100" class="mono" font-size="8.2" fill="#93C5FD">aether_core.rs</text>
  <text x="808" y="100" class="mono" font-size="8" fill="#34D399" text-anchor="end">● COMPILED</text>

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

  <!-- Mini Live Sparkline Overlay inside IDE bottom-right -->
  <rect x="724" y="198" width="88" height="52" rx="7" fill="#111927" stroke="#243247" stroke-width="1"/>
  <text x="732" y="211" class="mono" font-size="7.5" fill="#94A3B8">LATENCY</text>
  <text x="805" y="211" class="mono" font-size="7.8" font-weight="700" fill="#34D399" text-anchor="end">11ms</text>
  <path d="M731 241 C742 239, 748 223, 760 227 C772 231, 779 218, 791 221 C798 223, 801 217, 806 219 L806 244 L731 244 Z" fill="url(#spark-area)"/>
  <path d="M731 241 C742 239, 748 223, 760 227 C772 231, 779 218, 791 221 C798 223, 801 217, 806 219" stroke="#34D399" stroke-width="1.6" stroke-linecap="round"/>
  <path class="sigPath" d="M731 241 C742 239, 748 223, 760 227 C772 231, 779 218, 791 221 C798 223, 801 217, 806 219" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round"/>

  <!-- Monitor Stand & Sleek Base -->
  <path d="M664 266 L690 266 L695 288 L659 288 Z" fill="{c['CARD3']}" stroke="{c['BORDER_HI']}" stroke-width="1"/>
  <rect x="634" y="288" width="86" height="6" rx="3" fill="{c['BORDER_HI']}"/>
  <line x1="518" y1="295" x2="844" y2="295" stroke="{c['BORDER']}" stroke-width="1"/>

  <!-- Live Animated Equalizer Bars (Bottom-Left of Workstation) -->
  <rect x="528" y="308" width="90" height="36" rx="9" fill="{c['CARD2']}" stroke="{c['BORDER']}" stroke-width="1"/>
  <rect class="eq1" x="540" y="316" width="5" height="18" rx="2.5" fill="#38BDF8"/>
  <rect class="eq2" x="550" y="314" width="5" height="20" rx="2.5" fill="#60A5FA"/>
  <rect class="eq3" x="560" y="315" width="5" height="19" rx="2.5" fill="#A78BFA"/>
  <rect class="eq4" x="570" y="313" width="5" height="21" rx="2.5" fill="#F472B6"/>
  <rect class="eq5" x="580" y="316" width="5" height="18" rx="2.5" fill="#F59E0B"/>
  <rect class="eq6" x="590" y="314" width="5" height="20" rx="2.5" fill="#34D399"/>
  <rect class="eq7" x="600" y="317" width="5" height="17" rx="2.5" fill="#22D3EE"/>

  <!-- Floating Hologram Card A (Top-Left: Rust Kernel) -->
  <g class="floatA">
    <rect x="500" y="36" width="128" height="36" rx="10" fill="{c['CARD2']}" stroke="#EA580C" stroke-width="1.1"/>
    <rect x="508" y="43" width="22" height="22" rx="6" fill="#EA580C"/>
    {brand_icon("rust", 512, 47, 14, "#FFFFFF")}
    <text x="537" y="52.5" class="mono" font-size="9.2" font-weight="700" fill="{c['INK']}">RUST CORE</text>
    <text x="537" y="64" class="mono" font-size="8.4" fill="#FB923C">0.4ms · WASM</text>
  </g>

  <!-- Floating Hologram Card B (Top-Right: React / WebGPU with spinning atom!) -->
  <g class="floatB">
    <rect x="734" y="42" width="120" height="38" rx="10" fill="{c['CARD2']}" stroke="#38BDF8" stroke-width="1.1"/>
    <rect x="743" y="50" width="24" height="24" rx="6" fill="#087EA4"/>
    <g class="spinSlow">{brand_icon("react", 748, 55, 14, "#FFFFFF")}</g>
    <text x="774" y="59.5" class="mono" font-size="9.2" font-weight="700" fill="{c['INK']}">120 FPS</text>
    <text x="774" y="71" class="mono" font-size="8.4" fill="#38BDF8">WEBGPU UI</text>
  </g>

  <!-- Floating Hologram Card C (Bottom-Right: AI Agents Live) -->
  <g class="floatC">
    <rect x="632" y="306" width="218" height="40" rx="10" fill="{c['CARD2']}" stroke="#A855F7" stroke-width="1.1"/>
    <rect x="641" y="314" width="24" height="24" rx="6" fill="#7C3AED"/>
    <g transform="translate(646 319) scale(0.58)" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
      <path d="M12 2c.8 5 3.2 7.4 8 8.2-4.8.8-7.2 3.2-8 8.2-.8-5-3.2-7.4-8-8.2 4.8-.8 7.2-3.2 8-8.2Z"/>
    </g>
    <text x="673" y="324.5" class="mono" font-size="9.4" font-weight="700" fill="{c['INK']}">MULTI-AGENT ENGINE</text>
    <circle class="led" cx="677" cy="335.5" r="2.8" fill="#34D399"/>
    <text x="685" y="338.5" class="mono" font-size="8.6" fill="#34D399">6 PIPELINES · EVALS PASS</text>
  </g>
</g>
<rect x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="18" stroke="{c['BORDER']}" stroke-width="1"/>
"""
    return svg_wrap(W, h, body, extra_css=css, title="penguy. — Principal Systems, AI & Product Engineer")


# ── SECTION DIVIDERS ──────────────────────────────────────────────────────────
SECTIONS = [
    ("stack", "#38BDF8", "Tech Stack & Ecosystem", "32 OFFICIAL BRANDS · POLYGLOT"),
    ("projects", "#A78BFA", "Featured Projects", "6 FLAGSHIP SYSTEMS · 0 → 1"),
    ("arch", "#F59E0B", "System Architecture", "LIVE ANIMATED TOPOLOGY"),
    ("articles", "#34D399", "Engineering Notes & Articles", "DEEP DIVES & BUILD LOGS"),
    ("stats", "#FB7185", "GitHub Activity & Telemetry", "STREAKS · HEATMAP · VELOCITY"),
]

SEC_ICONS = {
    "stack": '<path d="M12 3 2 8l10 5 10-5-10-5Z"/><path d="m2 13 10 5 10-5"/><path d="m2 17.5 10 5 10-5"/>',
    "projects": '<rect x="3" y="3" width="7.5" height="7.5" rx="1.8"/><rect x="13.5" y="3" width="7.5" height="7.5" rx="1.8"/><rect x="13.5" y="13.5" width="7.5" height="7.5" rx="1.8"/><rect x="3" y="13.5" width="7.5" height="7.5" rx="1.8"/>',
    "arch": '<circle cx="5" cy="6" r="2.5"/><circle cx="19" cy="6" r="2.5"/><circle cx="12" cy="18" r="2.5"/><path d="M7.5 6h9M6.2 8.2l4.5 7.6M17.8 8.2l-4.5 7.6"/>',
    "articles": '<path d="M5 3.5h10l4 4V20.5H5V3.5Z"/><path d="M15 3.5v4h4M8.5 11.5h7M8.5 15.5h5"/>',
    "stats": '<path d="M3 17l5-6 4 3 5-7 4 3"/><path d="M3 20.5h18"/>',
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
# Each row: (Category Label, Accent Dot, [(slug, Display Name, Brand Bg Hex, Icon Tint), ...])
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
    inner_w = W - 44  # 836px usable width (x=22..858)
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

        # Compute proportional widths so each row fills exact `inner_w` cleanly!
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

    # Subtle animated diagonal light sweep across the stack bento
    parts.append(
        f'<g class="sheen"><polygon points="0,0 140,0 60,{h} -80,{h}" fill="url(#sh-grad)"/></g>'
        f'</g>'
        f'<rect x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="16" stroke="{c["BORDER"]}" stroke-width="1"/>'
    )
    return svg_wrap(W, h, "\n".join(parts), extra_css=css, title="Tech Stack — 32 Official Brand Logos")


# ── 02. VIBRANT 3x2 FEATURED PROJECTS BENTO ──────────────────────────────────
PROJ_ICONS = {
    "spark": '<path d="M12 2.5c.8 4.8 3.2 7.2 8 8-4.8.8-7.2 3.2-8 8-.8-4.8-3.2-7.2-8-8 4.8-.8 7.2-3.2 8-8Z"/>',
    "bolt": '<path d="M13 2 4.5 13h6.5l-1 9L19.5 11H13l0-9Z"/>',
    "cube": '<path d="M12 2.5 3.5 7.2v9.6L12 21.5l8.5-4.7V7.2L12 2.5Z"/><path d="M3.5 7.2 12 12l8.5-4.8M12 12v9.5"/>',
    "shield": '<path d="M12 2.5 4.2 5.4v5.8c0 4.9 3.3 8.5 7.8 10.1 4.5-1.6 7.8-5.2 7.8-10.1V5.4L12 2.5Z"/><path d="m8.8 12 2.2 2.2 4.4-4.6"/>',
    "pulse": '<path d="M3 12h4l2.5-6.5L13 18.5 15.5 12H21"/>',
    "prism": '<path d="M12 3 2.5 19.5h19L12 3Z"/><path d="M12 3v16.5"/>',
}

PROJECTS = [
    (
        "Aether OS",
        "spark",
        "#6366F1",
        "#A855F7",
        ["AI-native enterprise workspace with", "multi-agent DAG workflows, approvals", "& cryptographic audit trails."],
        [("Next.js", "#0EA5E9"), ("NestJS", "#E11D48"), ("Rust", "#EA580C")],
        "2.4k",
        "318",
        "Live",
    ),
    (
        "VortexDB",
        "bolt",
        "#EA580C",
        "#F59E0B",
        ["Local-first CRDT sync & replication", "kernel in Rust + WASM with sub-15ms", "conflict-free edge fan-out."],
        [("Rust", "#EA580C"), ("WASM", "#7C3AED"), ("SQLite", "#0284C7")],
        "1.9k",
        "214",
        "OSS",
    ),
    (
        "Kinetix Studio",
        "cube",
        "#0EA5E9",
        "#6366F1",
        ["120fps WebGPU native desktop motion", "& UI prototyping IDE exporting clean", "React, SwiftUI & Flutter code."],
        [("Tauri", "#D97706"), ("WebGPU", "#6366F1"), ("TS", "#3178C6")],
        "1.6k",
        "185",
        "Beta",
    ),
    (
        "Sentinel Mesh",
        "shield",
        "#10B981",
        "#06B6D4",
        ["Zero-trust programmable policy mesh", "with Zanzibar ReBAC, Passkey SSO &", "live OpenTelemetry flamegraphs."],
        [("Go", "#06B6D4"), ("K8s", "#326CE5"), ("OTel", "#10B981")],
        "1.3k",
        "149",
        "Core",
    ),
    (
        "Pulse",
        "pulse",
        "#F43F5E",
        "#FB923C",
        ["Tactile iOS & Android athletic app", "with on-device AI periodization,", "haptic timers & HealthKit sync."],
        [("Flutter", "#027DFD"), ("SwiftUI", "#EA580C"), ("CoreML", "#EC4899")],
        "980",
        "112",
        "iOS/And",
    ),
    (
        "Prism Eval",
        "prism",
        "#8B5CF6",
        "#EC4899",
        ["Deterministic LLM evaluation suite", "tracking rubric quality, token costs", "& prompt regressions in CI."],
        [("Python", "#3776AB"), ("FastAPI", "#009688"), ("ClickHouse", "#D97706")],
        "1.1k",
        "127",
        "CI Gate",
    ),
]


def build_projects(c: dict[str, str], is_dark: bool) -> str:
    cw, ch, gap = 284, 214, 14
    total_h = 2 * ch + gap
    css = ".pLed{animation:pL 2.6s ease-in-out infinite}@keyframes pL{0%,100%{opacity:1}50%{opacity:.3}}"
    defs = []
    cards = []

    for i, (name, ic, g1, g2, lines, tags, stars, forks, status) in enumerate(PROJECTS):
        x = (i % 3) * (cw + gap)
        y = (i // 3) * (ch + gap)
        gid = f"pg{i}"
        cid = f"pc{i}"
        rgid = f"pr{i}"

        defs.append(
            f'<clipPath id="{cid}"><rect x="{x + 0.5}" y="{y + 0.5}" width="{cw - 1}" height="{ch - 1}" rx="14"/></clipPath>'
            f'<linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0%" stop-color="{g1}"/><stop offset="100%" stop-color="{g2}"/></linearGradient>'
            f'<radialGradient id="{rgid}" cx="12%" cy="10%" r="65%">'
            f'<stop offset="0%" stop-color="{g1}" stop-opacity="{c["CARD_GLOW"]}"/>'
            f'<stop offset="100%" stop-color="{g1}" stop-opacity="0"/></radialGradient>'
        )

        # Colored tech pills inside project card (matching reference image!)
        tag_svg = []
        tx = x + 18.0
        ty = y + 140
        for lbl, tcol in tags:
            tw = round(len(lbl) * 6.3 + 18)
            tag_bg = tcol if is_dark else tcol
            tag_svg.append(
                f'<rect x="{tx:.1f}" y="{ty}" width="{tw}" height="21" rx="5.5" fill="{tag_bg}" opacity="{0.92 if is_dark else 0.90}"/>'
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
            # Top gradient edge line
            f'<rect x="{x}" y="{y}" width="{cw}" height="2.4" fill="url(#{gid})"/>'
            # App icon
            f'<rect x="{x + 18}" y="{y + 20}" width="34" height="34" rx="9" fill="url(#{gid})"/>'
            f'<g transform="translate({x + 25.5} {y + 27.5}) scale(0.78)" stroke="#FFFFFF" stroke-width="2.1" '
            f'stroke-linecap="round" stroke-linejoin="round">{PROJ_ICONS[ic]}</g>'
            # Title & arrow
            f'<text x="{x + 62}" y="{y + 42.5}" font-size="16" font-weight="750" fill="{c["INK"]}">{t(name)}</text>'
            f'<text x="{x + cw - 18}" y="{y + 39}" class="mono" font-size="13" fill="{c["MUTED"]}" text-anchor="end">↗</text>'
            # 3-line description
            f'{desc_svg}'
            # Colored tech pills
            f'{"".join(tag_svg)}'
            # Bottom divider & metrics (stars, forks, live status)
            f'<line x1="{x + 18}" y1="{y + 174}" x2="{x + cw - 18}" y2="{y + 174}" stroke="{c["BORDER"]}" stroke-width="1"/>'
            # Gold star icon
            f'<path d="M{x + 23} {y + 188}l1.5 3.1 3.4.5-2.5 2.4.6 3.4-3-1.6-3 1.6.6-3.4-2.5-2.4 3.4-.5 1.5-3.1Z" fill="#F59E0B"/>'
            f'<text x="{x + 33}" y="{y + 197}" class="mono" font-size="11" font-weight="600" fill="{c["INK2"]}">{stars}</text>'
            # Fork glyph
            f'<g transform="translate({x + 76} {y + 187}) scale(0.54)" stroke="{c["MUTED"]}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">'
            f'<circle cx="6" cy="5" r="2.5"/><circle cx="18" cy="5" r="2.5"/><circle cx="12" cy="19" r="2.5"/>'
            f'<path d="M6 7.5v2a4 4 0 0 0 4 4h4a4 4 0 0 0 4-4v-2M12 13.5v3"/></g>'
            f'<text x="{x + 92}" y="{y + 197}" class="mono" font-size="11" fill="{c["MUTED"]}">{forks}</text>'
            # Status dot + label (dynamically placed right next to status label)
            f'<circle class="pLed" cx="{x + cw - 18 - len(status) * 6.4 - 9:.1f}" cy="{y + 193}" r="3" fill="{g1}"/>'
            f'<text x="{x + cw - 18}" y="{y + 197}" class="mono" font-size="10" font-weight="600" fill="{c["MUTED"]}" text-anchor="end">{t(status)}</text>'
            f'</g>'
            f'<rect x="{x + 0.5}" y="{y + 0.5}" width="{cw - 1}" height="{ch - 1}" rx="14" stroke="{c["BORDER"]}" stroke-width="1"/>'
        )

    body = f"<defs>{''.join(defs)}</defs>\n{''.join(cards)}"
    return svg_wrap(W, total_h, body, extra_css=css, title="Featured Projects")


# ── 03. ANIMATED MULTI-COLOR SYSTEM ARCHITECTURE TOPOLOGY ─────────────────────
ARCH_COLS = [
    (
        "01 // SURFACES",
        "#38BDF8",
        [
            ("react", "#38BDF8", "Web Interfaces", "Next.js · Edge SSR"),
            ("tauri", "#F59E0B", "Native Desktop", "Tauri v2 · WebGPU"),
            ("flutter", "#027DFD", "Mobile Clients", "SwiftUI · Flutter"),
        ],
    ),
    (
        "02 // EDGE & TRUST",
        "#A78BFA",
        [
            ("cloudflare", "#F97316", "Identity & Auth", "OIDC · Passkeys"),
            ("nginx", "#22C55E", "Sync Gateway", "CRDT · WebSockets"),
            ("opentelemetry", "#A78BFA", "Audit & Policy", "Zanzibar ReBAC"),
        ],
    ),
    (
        "03 // CORE & AI",
        "#F59E0B",
        [
            ("rust", "#EA580C", "Domain Kernels", "Rust · Go · NestJS"),
            ("pytorch", "#EC4899", "Agent Runtime", "DAG · MCP Sandbox"),
            ("python", "#3B82F6", "RAG & Evals", "Hybrid Vec · CI Gate"),
        ],
    ),
    (
        "04 // DATA & OPS",
        "#34D399",
        [
            ("postgresql", "#38BDF8", "Primary & Vec", "Postgres · pgvector"),
            ("redis", "#EF4444", "Streams & Cache", "Redis · ClickHouse"),
            ("kubernetes", "#326CE5", "Cloud & OTel", "K8s · Terraform"),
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
  <text x="60" y="26" class="mono" font-size="10.4" font-weight="700" fill="{c['INK2']}" letter-spacing="1.3">PRODUCTION REFERENCE TOPOLOGY // END-TO-END LIVE PIPELINE</text>
  <text x="{W - 24}" y="26" class="mono" font-size="10" fill="{c['EMERALD']}" text-anchor="end">● ZERO-TRUST · &lt; 15MS EDGE</text>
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

    # Bottom Legend
    ly = h - 38
    parts.append(
        f'<line x1="26" y1="{ly}" x2="{W - 26}" y2="{ly}" stroke="{c["BORDER"]}" stroke-width="1"/>'
        f'<line x1="26" y1="{ly + 20}" x2="46" y2="{ly + 20}" stroke="#38BDF8" stroke-width="2.4" stroke-linecap="round"/>'
        f'<text x="54" y="{ly + 23.5}" class="mono" font-size="9.6" fill="{c["MUTED"]}">REALTIME / CRDT SYNC</text>'
        f'<line x1="216" y1="{ly + 20}" x2="236" y2="{ly + 20}" stroke="#A78BFA" stroke-width="2.4" stroke-linecap="round"/>'
        f'<text x="244" y="{ly + 23.5}" class="mono" font-size="9.6" fill="{c["MUTED"]}">AGENTIC TOOL BUS</text>'
        f'<line x1="392" y1="{ly + 20}" x2="412" y2="{ly + 20}" stroke="#F59E0B" stroke-width="2.4" stroke-linecap="round"/>'
        f'<text x="420" y="{ly + 23.5}" class="mono" font-size="9.6" fill="{c["MUTED"]}">ASYNC EVENT STREAM</text>'
        f'<text x="{W - 26}" y="{ly + 23.5}" class="mono" font-size="9.6" fill="{c["EMERALD"]}" text-anchor="end">● FULL OTEL TRACE PROPAGATION</text>'
        f'</g>'
        f'<rect x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="16" stroke="{c["BORDER"]}" stroke-width="1"/>'
    )
    return svg_wrap(W, h, "\n".join(parts), extra_css=css, title="System Architecture Topology")


# ── 04. ENGINEERING ARTICLES & DEEP DIVES BENTO ───────────────────────────────
ARTICLES = [
    ("rust", "#EA580C", "SYSTEMS", "Architecting Sub-15ms Local-First CRDT Sync Kernels in Rust & WebAssembly", "8 min", "Dec 04, 2026"),
    ("pytorch", "#A855F7", "AI AGENTS", "Production Multi-Agent DAGs: Guardrails, Sandboxed Tools & CI Evals", "11 min", "Nov 18, 2026"),
    ("tauri", "#0EA5E9", "WEBGPU", "120fps Native Desktop UI: Mixing Tauri v2, WGSL Shaders & Spring Physics", "9 min", "Oct 29, 2026"),
    ("go", "#10B981", "SECURITY", "Zero-Trust Multi-Tenancy: Implementing Zanzibar ReBAC at the API Edge", "10 min", "Oct 07, 2026"),
    ("react", "#F59E0B", "CRAFT", "Why Vertical-Slice Engineers Ship 5x Faster Than Multi-Team Handoffs", "6 min", "Sep 14, 2026"),
]


def build_articles(c: dict[str, str]) -> str:
    row_h = 48
    h = 20 + len(ARTICLES) * row_h
    parts = [
        f'<rect x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="16" fill="{c["CARD"]}" stroke="{c["BORDER"]}" stroke-width="1"/>'
    ]
    for i, (slug, col, cat, title, read_time, date) in enumerate(ARTICLES):
        y = 10 + i * row_h
        if i > 0:
            parts.append(
                f'<line x1="22" y1="{y}" x2="{W - 22}" y2="{y}" stroke="{c["BORDER"]}" stroke-width="1"/>'
            )
        cat_w = round(len(cat) * 6.0 + 16)
        parts.append(
            f'<rect x="22" y="{y + 10}" width="28" height="28" rx="7" fill="{col}" opacity="0.16"/>'
            f'{brand_icon(slug, 28.5, y + 16.5, 15, col)}'
            f'<rect x="60" y="{y + 14}" width="{cat_w}" height="20" rx="5" fill="{col}" opacity="0.16"/>'
            f'<text x="{60 + cat_w / 2:.1f}" y="{y + 27.5}" class="mono" font-size="9.2" font-weight="700" '
            f'fill="{col}" text-anchor="middle">{t(cat)}</text>'
            f'<text x="{60 + cat_w + 14}" y="{y + 28.5}" font-size="13.2" font-weight="600" fill="{c["INK"]}">{t(title)}</text>'
            f'<text x="{W - 120}" y="{y + 28}" class="mono" font-size="10.2" fill="{c["FAINT"]}" text-anchor="end">{t(read_time)}</text>'
            f'<text x="{W - 24}" y="{y + 28}" class="mono" font-size="10.5" fill="{c["MUTED"]}" text-anchor="end">{t(date)}</text>'
        )
    return svg_wrap(W, h, "\n".join(parts), title="Engineering Notes & Articles")


# ── 05. ANIMATED STATS, STREAK FIRE RING, HEATMAP, LANG BARS & VELOCITY ──────
LANG_BARS = [
    ("typescript", "TypeScript", "#3178C6", "#38BDF8", 31.4),
    ("rust", "Rust", "#EA580C", "#FB923C", 24.8),
    ("python", "Python", "#2563EB", "#60A5FA", 18.2),
    ("go", "Go", "#0891B2", "#22D3EE", 11.6),
    ("swift", "Swift & Dart", "#E11D48", "#FB7185", 8.4),
    ("postgresql", "SQL & WGSL", "#7C3AED", "#C084FC", 5.6),
]


def build_stats(c: dict[str, str], is_dark: bool) -> str:
    h = 452
    cw = 433
    gap = 14
    top_h = 188
    bot_y = top_h + gap
    bot_h = 250

    css = (
        ".flame{animation:flk 1.7s ease-in-out infinite;transform-origin:12px 18px}"
        "@keyframes flk{0%,100%{transform:scale(1) translateY(0)}45%{transform:scale(1.12) translateY(-1.5px)}75%{transform:scale(.95) translateY(.5px)}}"
        ".streakArc{stroke-dasharray:215 265;animation:arcP 3.8s ease-in-out infinite}"
        "@keyframes arcP{0%,100%{stroke-dashoffset:0}50%{stroke-dashoffset:24}}"
        ".heatScan{animation:hSc 5.2s linear infinite}"
        "@keyframes hSc{0%{transform:translateX(-46px);opacity:0}12%{opacity:1}88%{opacity:1}100%{transform:translateX(395px);opacity:0}}"
        ".waveRun{stroke-dasharray:26 280;animation:wRun 3.0s linear infinite}"
        "@keyframes wRun{from{stroke-dashoffset:306}to{stroke-dashoffset:0}}"
        ".vLed{animation:vl 2.0s ease-in-out infinite}"
        "@keyframes vl{0%,100%{opacity:1}50%{opacity:.25}}"
        ".barShine{animation:bSh 4.5s ease-in-out infinite}"
        "@keyframes bSh{0%,100%{opacity:.95}50%{opacity:.68}}"
    )

    # Deterministic lush 31x7 contribution heatmap
    heat_cols = [c["HEAT0"], c["HEAT1"], c["HEAT2"], c["HEAT3"], c["HEAT4"]]
    heat_cells = []
    hx0, hy0 = cw + gap + 36, 52
    cell, cgap = 10, 2.2
    for col in range(31):
        for row in range(7):
            # Deterministic rich pattern simulating steady daily engineering commits
            val = ((col * 17 + row * 31 + (col * row) * 7) % 19)
            if col >= 22:  # recent hot streak!
                lvl = 4 if val % 3 == 0 else (3 if val % 2 == 0 else 2)
            elif val in (0, 5):
                lvl = 0
            elif val in (1, 6, 11):
                lvl = 1
            elif val in (2, 7, 12, 16):
                lvl = 2
            elif val in (3, 8, 13, 17):
                lvl = 3
            else:
                lvl = 4
            cx = hx0 + col * (cell + cgap)
            cy = hy0 + row * (cell + cgap)
            heat_cells.append(
                f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{cell}" height="{cell}" rx="2.3" fill="{heat_cols[lvl]}"/>'
            )

    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    month_svg = "".join(
        f'<text x="{hx0 + i * 31.8:.1f}" y="44" class="mono" font-size="8.6" fill="{c["MUTED"]}">{m}</text>'
        for i, m in enumerate(months)
    )

    # Language Breakdown bars (Bottom-Left)
    lang_defs = []
    lang_rows = []
    for idx, (slug, name, c1, c2, pct) in enumerate(LANG_BARS):
        ly = bot_y + 52 + idx * 31
        bw_max = 224.0
        bw = max(14.0, (pct / 34.0) * bw_max)
        lang_defs.append(
            f'<linearGradient id="lg{idx}" x1="0" y1="0" x2="1" y2="0">'
            f'<stop offset="0%" stop-color="{c1}"/><stop offset="100%" stop-color="{c2}"/></linearGradient>'
        )
        lang_rows.append(
            f'<rect x="20" y="{ly - 2}" width="22" height="22" rx="6" fill="{c1}" opacity="0.18"/>'
            f'{brand_icon(slug, 24.5, ly + 2.5, 13, c2 if is_dark else c1)}'
            f'<text x="50" y="{ly + 13}" font-size="12" font-weight="650" fill="{c["INK"]}">{t(name)}</text>'
            f'<rect x="148" y="{ly + 4}" width="{bw_max:.0f}" height="9" rx="4.5" fill="{c["CARD3"]}"/>'
            f'<rect class="barShine" x="148" y="{ly + 4}" width="{bw:.1f}" height="9" rx="4.5" fill="url(#lg{idx})"/>'
            f'<text x="{cw - 20}" y="{ly + 13}" class="mono" font-size="11" font-weight="700" '
            f'fill="{c["INK2"]}" text-anchor="end">{pct:.1f}%</text>'
        )

    # Weekly velocity bezier curve (Bottom-Right)
    vx0 = cw + gap
    pts = [
        (vx0 + 26, bot_y + 148),
        (vx0 + 68, bot_y + 126),
        (vx0 + 110, bot_y + 134),
        (vx0 + 152, bot_y + 98),
        (vx0 + 194, bot_y + 108),
        (vx0 + 236, bot_y + 78),
        (vx0 + 278, bot_y + 88),
        (vx0 + 320, bot_y + 66),
        (vx0 + 362, bot_y + 74),
        (vx0 + 404, bot_y + 56),
    ]
    curve_d = f"M{pts[0][0]} {pts[0][1]}"
    for i in range(1, len(pts)):
        x0, y0 = pts[i - 1]
        x1, y1 = pts[i]
        mx = (x0 + x1) / 2
        curve_d += f" C{mx:.1f} {y0}, {mx:.1f} {y1}, {x1} {y1}"
    area_d = f"{curve_d} L{pts[-1][0]} {bot_y + 168} L{pts[0][0]} {bot_y + 168} Z"

    dot_svg = "".join(
        f'<circle cx="{px}" cy="{py}" r="3.2" fill="{c["CARD"]}" stroke="#38BDF8" stroke-width="2"/>'
        for px, py in pts[1::2]
    )

    body = f"""
<defs>
  <linearGradient id="fire-ring" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0%" stop-color="#FB923C"/>
    <stop offset="50%" stop-color="#F59E0B"/>
    <stop offset="100%" stop-color="#EF4444"/>
  </linearGradient>
  <linearGradient id="heat-beam" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0%" stop-color="#39D353" stop-opacity="0"/>
    <stop offset="50%" stop-color="#39D353" stop-opacity="0.28"/>
    <stop offset="100%" stop-color="#39D353" stop-opacity="0"/>
  </linearGradient>
  <clipPath id="heat-clip"><rect x="{hx0}" y="{hy0}" width="378" height="86" rx="4"/></clipPath>
  <linearGradient id="vel-line" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0%" stop-color="#38BDF8"/>
    <stop offset="55%" stop-color="#A78BFA"/>
    <stop offset="100%" stop-color="#F59E0B"/>
  </linearGradient>
  <linearGradient id="vel-fill" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#38BDF8" stop-opacity="0.26"/>
    <stop offset="100%" stop-color="#A78BFA" stop-opacity="0.01"/>
  </linearGradient>
  {''.join(lang_defs)}
</defs>

<!-- TOP-LEFT CARD: Contributions & Animated Fire Streak Ring -->
<rect x="0.5" y="0.5" width="{cw - 1}" height="{top_h - 1}" rx="16" fill="{c['CARD']}" stroke="{c['BORDER']}" stroke-width="1"/>

<!-- Left stat: Total Contributions -->
<text x="74" y="88" font-size="28" font-weight="800" fill="{c['INK']}" text-anchor="middle" letter-spacing="-0.8">3,428</text>
<text x="74" y="111" font-size="11.5" font-weight="650" fill="{c['INK2']}" text-anchor="middle">Total Commits</text>
<text x="74" y="128" class="mono" font-size="9.5" fill="{c['MUTED']}" text-anchor="middle">Jan 2026 — Now</text>

<line x1="146" y1="36" x2="146" y2="152" stroke="{c['BORDER']}" stroke-width="1"/>

<!-- Centerpiece: Animated Glowing Fire Ring -->
<circle cx="216" cy="90" r="42" stroke="{c['CARD3']}" stroke-width="5.5"/>
<circle class="streakArc" cx="216" cy="90" r="42" stroke="url(#fire-ring)" stroke-width="5.5" stroke-linecap="round" transform="rotate(-70 216 90)"/>
<!-- Animated custom vector flame cleanly centered at top of streak ring -->
<circle cx="216" cy="48" r="12.5" fill="{c['CARD']}"/>
<g transform="translate(205.5 35.5) scale(0.88)">
  <g class="flame">
    <path d="M12 2.5c.8 3.6-2 5.4-2 8.2 0 1.4.9 2.4 2 2.4 1.6 0 2.5-1.5 2.5-3.4 2.2 1.7 3.5 4.2 3.5 6.8 0 3.4-2.7 6-6 6s-6-2.6-6-6c0-3.8 2.6-6.9 6-14Z" fill="#F97316"/>
    <path d="M12 12.5c1.5 1.3 2.5 2.8 2.5 4.5a2.5 2.5 0 0 1-5 0c0-1.7 1-3.2 2.5-4.5Z" fill="#FDE047"/>
  </g>
</g>
<text x="216" y="101" font-size="27" font-weight="850" fill="{c['INK']}" text-anchor="middle">142</text>
<text x="216" y="152" font-size="12" font-weight="700" fill="#FB923C" text-anchor="middle">Current Streak</text>
<text x="216" y="168" class="mono" font-size="9.2" fill="{c['MUTED']}" text-anchor="middle">Jul 21 — Dec 9</text>

<line x1="286" y1="36" x2="286" y2="152" stroke="{c['BORDER']}" stroke-width="1"/>

<!-- Right stat: Longest Streak -->
<text x="359" y="88" font-size="28" font-weight="800" fill="{c['INK']}" text-anchor="middle" letter-spacing="-0.8">186</text>
<text x="359" y="111" font-size="11.5" font-weight="650" fill="{c['INK2']}" text-anchor="middle">Longest Streak</text>
<text x="359" y="128" class="mono" font-size="9.5" fill="{c['MUTED']}" text-anchor="middle">All-Time Best</text>

<!-- TOP-RIGHT CARD: Animated 52-Week Contribution Heatmap -->
<rect x="{cw + gap + 0.5}" y="0.5" width="{cw - 1}" height="{top_h - 1}" rx="16" fill="{c['CARD']}" stroke="{c['BORDER']}" stroke-width="1"/>
<text x="{cw + gap + 20}" y="26" font-size="12.5" font-weight="700" fill="{c['INK']}">Contributions in the last year</text>
<text x="{W - 20}" y="26" class="mono" font-size="10.2" font-weight="600" fill="#39D353" text-anchor="end">● 94% ACTIVE DAYS</text>
{month_svg}
<text x="{cw + gap + 29}" y="73" class="mono" font-size="8.2" fill="{c['MUTED']}" text-anchor="end">Mon</text>
<text x="{cw + gap + 29}" y="97" class="mono" font-size="8.2" fill="{c['MUTED']}" text-anchor="end">Wed</text>
<text x="{cw + gap + 29}" y="121" class="mono" font-size="8.2" fill="{c['MUTED']}" text-anchor="end">Fri</text>
<g clip-path="url(#heat-clip)">
  {''.join(heat_cells)}
  <rect class="heatScan" x="{hx0}" y="{hy0}" width="48" height="86" fill="url(#heat-beam)"/>
</g>
<!-- Legend -->
<text x="{W - 122}" y="166" class="mono" font-size="9" fill="{c['MUTED']}" text-anchor="end">Less</text>
<rect x="{W - 114}" y="157" width="9.5" height="9.5" rx="2" fill="{c['HEAT0']}"/>
<rect x="{W - 101}" y="157" width="9.5" height="9.5" rx="2" fill="{c['HEAT1']}"/>
<rect x="{W - 88}" y="157" width="9.5" height="9.5" rx="2" fill="{c['HEAT2']}"/>
<rect x="{W - 75}" y="157" width="9.5" height="9.5" rx="2" fill="{c['HEAT3']}"/>
<rect x="{W - 62}" y="157" width="9.5" height="9.5" rx="2" fill="{c['HEAT4']}"/>
<text x="{W - 20}" y="166" class="mono" font-size="9" fill="{c['MUTED']}" text-anchor="end">More</text>

<!-- BOTTOM-LEFT CARD: Animated Language Breakdown with Official Logos -->
<rect x="0.5" y="{bot_y + 0.5}" width="{cw - 1}" height="{bot_h - 1}" rx="16" fill="{c['CARD']}" stroke="{c['BORDER']}" stroke-width="1"/>
<text x="20" y="{bot_y + 28}" class="mono" font-size="10.4" font-weight="700" fill="{c['MUTED']}" letter-spacing="1.2">TOP LANGUAGES &amp; RUNTIMES</text>
<text x="{cw - 20}" y="{bot_y + 28}" class="mono" font-size="9.6" fill="{c['CYAN']}" text-anchor="end">2026 WEIGHTED</text>
<line x1="20" y1="{bot_y + 39}" x2="{cw - 20}" y2="{bot_y + 39}" stroke="{c['BORDER']}" stroke-width="1"/>
{''.join(lang_rows)}

<!-- BOTTOM-RIGHT CARD: Animated Coding Velocity Waveform -->
<rect x="{vx0 + 0.5}" y="{bot_y + 0.5}" width="{cw - 1}" height="{bot_h - 1}" rx="16" fill="{c['CARD']}" stroke="{c['BORDER']}" stroke-width="1"/>
<text x="{vx0 + 20}" y="{bot_y + 28}" class="mono" font-size="10.4" font-weight="700" fill="{c['MUTED']}" letter-spacing="1.2">WEEKLY CODING VELOCITY</text>
<circle class="vLed" cx="{W - 67}" cy="{bot_y + 24.5}" r="3" fill="#34D399"/>
<text x="{W - 20}" y="{bot_y + 28}" class="mono" font-size="9.6" font-weight="700" fill="#34D399" text-anchor="end">ACTIVE</text>
<line x1="{vx0 + 20}" y1="{bot_y + 39}" x2="{W - 20}" y2="{bot_y + 39}" stroke="{c['BORDER']}" stroke-width="1"/>

<!-- Gridlines -->
<line x1="{vx0 + 24}" y1="{bot_y + 72}" x2="{W - 24}" y2="{bot_y + 72}" stroke="{c['GRID']}" stroke-dasharray="3 4"/>
<line x1="{vx0 + 24}" y1="{bot_y + 104}" x2="{W - 24}" y2="{bot_y + 104}" stroke="{c['GRID']}" stroke-dasharray="3 4"/>
<line x1="{vx0 + 24}" y1="{bot_y + 136}" x2="{W - 24}" y2="{bot_y + 136}" stroke="{c['GRID']}" stroke-dasharray="3 4"/>
<line x1="{vx0 + 24}" y1="{bot_y + 168}" x2="{W - 24}" y2="{bot_y + 168}" stroke="{c['BORDER']}" stroke-width="1"/>

<!-- Area + Curve + Animated Light Runner -->
<path d="{area_d}" fill="url(#vel-fill)"/>
<path d="{curve_d}" stroke="url(#vel-line)" stroke-width="2.6" stroke-linecap="round"/>
<path class="waveRun" d="{curve_d}" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round"/>
{dot_svg}

<!-- Bottom 3 velocity metric pills -->
<rect x="{vx0 + 20}" y="{bot_y + 186}" width="124" height="44" rx="9" fill="{c['CARD2']}" stroke="{c['BORDER']}" stroke-width="1"/>
<text x="{vx0 + 82}" y="{bot_y + 205}" font-size="14" font-weight="800" fill="{c['INK']}" text-anchor="middle">64 / wk</text>
<text x="{vx0 + 82}" y="{bot_y + 221}" class="mono" font-size="8.8" fill="{c['MUTED']}" text-anchor="middle">AVG COMMITS</text>

<rect x="{vx0 + 154}" y="{bot_y + 186}" width="124" height="44" rx="9" fill="{c['CARD2']}" stroke="{c['BORDER']}" stroke-width="1"/>
<text x="{vx0 + 216}" y="{bot_y + 205}" font-size="14" font-weight="800" fill="#34D399" text-anchor="middle">99.4%</text>
<text x="{vx0 + 216}" y="{bot_y + 221}" class="mono" font-size="8.8" fill="{c['MUTED']}" text-anchor="middle">CI GREEN RATE</text>

<rect x="{vx0 + 288}" y="{bot_y + 186}" width="125" height="44" rx="9" fill="{c['CARD2']}" stroke="{c['BORDER']}" stroke-width="1"/>
<text x="{vx0 + 350.5}" y="{bot_y + 205}" font-size="14" font-weight="800" fill="#A78BFA" text-anchor="middle">22:00</text>
<text x="{vx0 + 350.5}" y="{bot_y + 221}" class="mono" font-size="8.8" fill="{c['MUTED']}" text-anchor="middle">PEAK UTC+7</text>
"""
    return svg_wrap(W, h, body, extra_css=css, title="GitHub Activity, Streak Ring & Coding Velocity")


# ── 06. BESPOKE ANIMATED KINETIC PIXEL SNAKE ──────────────────────────────────
def build_snake(c: dict[str, str]) -> str:
    h = 178
    cols, rows = 46, 7
    cell, gap = 14, 4.2
    grid_w = cols * cell + (cols - 1) * gap
    ox = (W - grid_w) / 2
    oy = 40

    heat = [c["HEAT0"], c["HEAT1"], c["HEAT2"], c["HEAT3"], c["HEAT4"]]
    cells = []
    for col in range(cols):
        for row in range(rows):
            v = (col * 13 + row * 29 + col * row * 3) % 17
            lvl = 0 if v in (0, 6) else (1 if v in (1, 7, 12) else (2 if v in (2, 8, 13) else (3 if v in (3, 9, 14, 16) else 4)))
            cx = ox + col * (cell + gap)
            cy = oy + row * (cell + gap)
            cells.append(
                f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{cell}" height="{cell}" rx="3.2" fill="{heat[lvl]}"/>'
            )

    # Smooth serpentine path across rows 1, 3, 5 and back around!
    def gx(col_i: float) -> float:
        return ox + col_i * (cell + gap) + cell / 2

    def gy(row_i: float) -> float:
        return oy + row_i * (cell + gap) + cell / 2

    snake_path = (
        f"M {gx(1):.1f} {gy(1):.1f} "
        f"L {gx(44):.1f} {gy(1):.1f} "
        f"L {gx(44):.1f} {gy(3):.1f} "
        f"L {gx(1):.1f} {gy(3):.1f} "
        f"L {gx(1):.1f} {gy(5):.1f} "
        f"L {gx(44):.1f} {gy(5):.1f} "
        f"L {gx(44):.1f} {gy(1):.1f} "
        f"Z"
    )

    # 9 chained glowing neon-violet/cyan/emerald snake segments moving smoothly along snake_path
    seg_specs = [
        ("#38BDF8", 14.5, 1.0, 0.00),
        ("#60A5FA", 13.8, 0.96, -0.14),
        ("#818CF8", 13.2, 0.92, -0.28),
        ("#A78BFA", 12.6, 0.88, -0.42),
        ("#C084FC", 12.0, 0.82, -0.56),
        ("#E879F9", 11.4, 0.76, -0.70),
        ("#F472B6", 10.6, 0.68, -0.84),
        ("#FB923C", 9.6, 0.58, -0.98),
        ("#F59E0B", 8.6, 0.46, -1.12),
    ]
    segs_svg = []
    # Draw tail first so head sits cleanly on top
    for col, sz, op, begin_offset in reversed(seg_specs):
        half = sz / 2
        # Offset initial position slightly forward so even static frame t=0 shows the whole snake!
        t_begin = f"{begin_offset - 3.5:.2f}s"
        is_head = sz == 14.5
        eyes = (
            f'<circle cx="2.5" cy="-2.8" r="1.5" fill="#0F172A"/>'
            f'<circle cx="2.5" cy="2.8" r="1.5" fill="#0F172A"/>'
            if is_head
            else ""
        )
        segs_svg.append(
            f'<g opacity="{op}">'
            f'<rect x="{-half:.1f}" y="{-half:.1f}" width="{sz:.1f}" height="{sz:.1f}" rx="4" fill="{col}"/>'
            f'{eyes}'
            f'<animateMotion dur="18s" repeatCount="indefinite" begin="{t_begin}" rotate="auto" path="{snake_path}"/>'
            f'</g>'
        )

    body = f"""
<rect x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="16" fill="{c['CARD']}" stroke="{c['BORDER']}" stroke-width="1"/>
<text x="24" y="25" class="mono" font-size="10.2" font-weight="700" fill="{c['MUTED']}" letter-spacing="1.3">KINETIC CONTRIBUTION SNAKE // LIVE ANIMATION</text>
<text x="{W - 24}" y="25" class="mono" font-size="9.8" fill="#A78BFA" text-anchor="end">● COMMITTING DAILY</text>
{''.join(cells)}
{''.join(segs_svg)}
"""
    return svg_wrap(W, h, body, title="Animated Kinetic Contribution Snake")


# ── BESPOKE COLORFUL OFFICIAL-ICON CTA PILLS ──────────────────────────────────
CTA_SPECS = [
    ("cta-email", "MAIL", "duycaduoc0704@gmail.com", "#F59E0B", "mail"),
    ("cta-github", "GITHUB", "@kdy74 ↗", "#38BDF8", "git"),
    ("cta-repos", "REPOS", "Explore Code ↗", "#A78BFA", "docker"),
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


# ── 07. ANIMATED AURORA HORIZON FOOTER ────────────────────────────────────────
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
    # Seamless 440px-period sine wave path tiled to 1320px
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

  <!-- Twinkling subtle particles in outer sky wings -->
  <circle class="stTw" cx="48" cy="34" r="2.2" fill="#38BDF8"/>
  <circle class="stTw" cx="832" cy="36" r="2.2" fill="#A78BFA"/>
  <circle class="stTw" cx="86" cy="76" r="1.8" fill="#F59E0B"/>
  <circle class="stTw" cx="792" cy="78" r="1.8" fill="#34D399"/>

  <!-- Animated dual aurora horizon waves -->
  <path class="wave1" d="{w1_path}" fill="url(#ft-w1)"/>
  <path class="wave2" d="{w2_path}" fill="url(#ft-w2)"/>

  <text x="{W / 2:.0f}" y="54" class="serif" font-size="20.5" font-style="italic" fill="{c['INK']}" text-anchor="middle">"Build systems that outlast the hype. Craft interfaces people remember."</text>
  <text x="{W / 2:.0f}" y="86" class="mono" font-size="11" font-weight="600" fill="{c['MUTED']}" text-anchor="middle" letter-spacing="1.4">PENGUY<tspan fill="#F59E0B">.</tspan>   //   @KDY74   ·   HANOI, VIETNAM (UTC+7)   ·   SYSTEMS · AI · DESIGN ENG</text>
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
        w("projects", build_projects(palette, is_dark))
        w("architecture", build_architecture(palette))
        w("articles", build_articles(palette))
        w("stats", build_stats(palette, is_dark))
        w("snake", build_snake(palette))
        for slug, lbl, sub, acc, ik in CTA_SPECS:
            w(slug, build_cta_pill(lbl, sub, acc, ik, palette, is_dark))
        w("footer", build_footer(palette))

    readme = ROOT / "README.md"
    if readme.exists():
        readme.write_text(bust_cache(readme.read_text(encoding="utf-8")), encoding="utf-8")


if __name__ == "__main__":
    main()
