#!/usr/bin/env python3
"""Generate bespoke dual-theme architectural SVG plates for the kdy74 GitHub profile.

Runs locally or in GitHub Actions (see .github/workflows/build-profile.yml).
Pure Python standard library; deterministic output with content-hashed filenames.
"""
from __future__ import annotations

import hashlib
import re
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "generated"

W = 880

# ── Palettes ──────────────────────────────────────────────────────────────────
# Calibrated to sit seamlessly on GitHub Dark (#0D1117) and GitHub Light (#FFFFFF).
# Restrained Swiss-architectural palette: obsidian/paper neutrals + brushed amber + blueprint blue.
THEMES: dict[str, dict[str, str]] = {
    "dark": dict(
        CANVAS="#0D1117",
        SURFACE="#11161F",
        SURFACE2="#161D29",
        SURFACE3="#1C2434",
        BORDER="#242E3F",
        BORDER_HI="#334157",
        GRID="#1C2433",
        INK="#F1F5F9",
        INK2="#B6C2D2",
        MUTED="#7A889E",
        FAINT="#475569",
        ACCENT="#E5A952",
        ACCENT_BG="#261E14",
        ACCENT_BORDER="#594324",
        TECH="#79C0FF",
        TECH_BG="#122133",
        TECH_BORDER="#244366",
        OK="#3FB950",
        OK_BG="#112619",
        OK_BORDER="#234D32",
        GLOW_A_OP="0.11",
        GLOW_B_OP="0.09",
    ),
    "light": dict(
        CANVAS="#FFFFFF",
        SURFACE="#FAFBFD",
        SURFACE2="#F2F5F9",
        SURFACE3="#E8EEF6",
        BORDER="#DCE3EE",
        BORDER_HI="#C5D1E0",
        GRID="#E3EAF3",
        INK="#0F172A",
        INK2="#334155",
        MUTED="#64748B",
        FAINT="#94A3B8",
        ACCENT="#B45309",
        ACCENT_BG="#FDF4E7",
        ACCENT_BORDER="#E8C69A",
        TECH="#0969DA",
        TECH_BG="#EDF5FF",
        TECH_BORDER="#B6D4F8",
        OK="#1A7F37",
        OK_BG="#EAF8EE",
        OK_BORDER="#AADDB9",
        GLOW_A_OP="0.07",
        GLOW_B_OP="0.06",
    ),
}

SANS = "-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Inter', 'Segoe UI', Helvetica, Arial, sans-serif"
SERIF = "Georgia, 'Iowan Old Style', 'Palatino Linotype', 'Times New Roman', serif"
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
        f"{title_tag}"
        f"<style>{css}</style>\n"
        f"{body}\n"
        f"</svg>\n"
    )


def corner_marks(w: int, h: int, pad: int, color: str) -> str:
    """Delicate Swiss registration crosshairs at the four corners."""
    pts = [(pad, pad), (w - pad, pad), (pad, h - pad), (w - pad, h - pad)]
    segs = []
    for cx, cy in pts:
        segs.append(
            f'<path d="M{cx - 4} {cy}h8M{cx} {cy - 4}v8" '
            f'stroke="{color}" stroke-width="1" stroke-linecap="square" opacity="0.65"/>'
        )
    return "".join(segs)


def mono_chip(
    x: float,
    y: float,
    label: str,
    c: dict[str, str],
    *,
    primary: bool = False,
    dot: bool = False,
    height: int = 24,
    font_size: float = 10.8,
) -> tuple[str, float]:
    """Render a crisp monospaced chip and return (svg_str, width)."""
    char_w = font_size * 0.615
    left_pad = 19 if dot else 10
    right_pad = 10
    w = round(len(label) * char_w + left_pad + right_pad)
    fill = c["ACCENT_BG"] if (primary and not dot) else c["SURFACE2"]
    stroke = c["ACCENT_BORDER"] if primary else c["BORDER"]
    txt_col = c["ACCENT"] if (primary and not dot) else (c["INK"] if primary else c["INK2"])

    dot_svg = ""
    if dot:
        if primary:
            dot_svg = f'<circle cx="{x + 10}" cy="{y + height / 2}" r="2.7" fill="{c["ACCENT"]}"/>'
        else:
            dot_svg = (
                f'<circle cx="{x + 10}" cy="{y + height / 2}" r="2.5" '
                f'fill="none" stroke="{c["MUTED"]}" stroke-width="1.2"/>'
            )

    text_y = y + height / 2 + font_size * 0.35
    el = (
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{height}" rx="6" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="1"/>'
        f"{dot_svg}"
        f'<text x="{x + left_pad:.1f}" y="{text_y:.1f}" class="mono" '
        f'font-size="{font_size}" font-weight="{600 if primary else 500}" fill="{txt_col}">{t(label)}</text>'
    )
    return el, float(w)


def chip_row(
    x: float,
    y: float,
    labels: list[str],
    c: dict[str, str],
    gap: float = 7.0,
    height: int = 23,
    font_size: float = 10.5,
) -> str:
    out = []
    cx = x
    for lbl in labels:
        el, w = mono_chip(cx, y, lbl, c, height=height, font_size=font_size)
        out.append(el)
        cx += w + gap
    return "".join(out)


# ── 00. HERO PLATE ────────────────────────────────────────────────────────────
MANIFEST_ROWS = [
    ("HANDLE", "penguy. (@kdy74)"),
    ("SCOPE", "0 → 1 Architecture & Ship"),
    ("CORE", "Rust · TS · Go · Py · Swift"),
    ("SURFACES", "Web · Desktop · Mobile"),
    ("AI STACK", "Agents · RAG · MCP · Evals"),
    ("LOCATION", "Hanoi, VN  ·  UTC+7"),
]

HERO_PILLARS = [
    ("01", "SYSTEMS"),
    ("02", "APPLIED AI"),
    ("03", "DESIGN ENG"),
    ("04", "SECURITY"),
]


def build_hero(c: dict[str, str]) -> str:
    h = 358
    manifest_parts = []
    for i, (k, v) in enumerate(MANIFEST_ROWS):
        ry = 136 + i * 31
        if i > 0:
            manifest_parts.append(
                f'<line x1="544" y1="{ry - 19}" x2="830" y2="{ry - 19}" stroke="{c["BORDER"]}" stroke-width="1"/>'
            )
        manifest_parts.append(
            f'<text x="544" y="{ry}" class="mono" font-size="10.2" font-weight="600" '
            f'fill="{c["MUTED"]}" letter-spacing="1.1">{t(k)}</text>'
            f'<text x="628" y="{ry}" class="mono" font-size="11.2" font-weight="500" '
            f'fill="{c["INK"]}">{t(v)}</text>'
        )

    pillar_parts = []
    px = 38.0
    for idx, label in HERO_PILLARS:
        w = round(len(label) * 6.8 + 42)
        pillar_parts.append(
            f'<rect x="{px:.1f}" y="294" width="{w}" height="28" rx="6" '
            f'fill="{c["SURFACE2"]}" stroke="{c["BORDER"]}" stroke-width="1"/>'
            f'<text x="{px + 10:.1f}" y="311.8" class="mono" font-size="10" font-weight="700" '
            f'fill="{c["ACCENT"]}">{idx}</text>'
            f'<text x="{px + 29:.1f}" y="311.8" class="mono" font-size="10.4" font-weight="600" '
            f'fill="{c["INK2"]}" letter-spacing="0.6">{t(label)}</text>'
        )
        px += w + 8

    css = (
        ".led{animation:ledPulse 2.8s ease-in-out infinite}"
        "@keyframes ledPulse{0%,100%{opacity:1}50%{opacity:.28}}"
        ".ring{animation:ringBreath 2.8s ease-in-out infinite;transform-origin:636px 23px}"
        "@keyframes ringBreath{0%,100%{opacity:.45;transform:scale(1)}50%{opacity:.05;transform:scale(1.6)}}"
    )

    body = f"""
<defs>
  <clipPath id="hero-clip"><rect x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="16"/></clipPath>
  <pattern id="dot-grid" width="22" height="22" patternUnits="userSpaceOnUse">
    <circle cx="1.2" cy="1.2" r="1" fill="{c['GRID']}"/>
  </pattern>
  <radialGradient id="glow-amber" cx="14%" cy="18%" r="55%">
    <stop offset="0%" stop-color="{c['ACCENT']}" stop-opacity="{c['GLOW_A_OP']}"/>
    <stop offset="100%" stop-color="{c['ACCENT']}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="glow-tech" cx="88%" cy="84%" r="52%">
    <stop offset="0%" stop-color="{c['TECH']}" stop-opacity="{c['GLOW_B_OP']}"/>
    <stop offset="100%" stop-color="{c['TECH']}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="top-sheen" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0%" stop-color="{c['ACCENT']}" stop-opacity="0.7"/>
    <stop offset="28%" stop-color="{c['BORDER_HI']}" stop-opacity="0.7"/>
    <stop offset="100%" stop-color="{c['BORDER']}" stop-opacity="0.2"/>
  </linearGradient>
</defs>

<g clip-path="url(#hero-clip)">
  <rect width="{W}" height="{h}" fill="{c['SURFACE']}"/>
  <rect width="{W}" height="{h}" fill="url(#dot-grid)"/>
  <rect width="{W}" height="{h}" fill="url(#glow-amber)"/>
  <rect width="{W}" height="{h}" fill="url(#glow-tech)"/>

  <!-- Top architectural meta bar -->
  <rect x="0" y="0" width="{W}" height="46" fill="{c['SURFACE2']}" opacity="0.62"/>
  <line x1="0" y1="46.5" x2="{W}" y2="46.5" stroke="{c['BORDER']}" stroke-width="1"/>

  <!-- Monogram badge -->
  <rect x="38" y="13" width="20" height="20" rx="5" fill="{c['SURFACE3']}" stroke="{c['BORDER_HI']}" stroke-width="1"/>
  <text x="44.5" y="27" font-size="12.5" font-weight="800" fill="{c['INK']}">p<tspan fill="{c['ACCENT']}">.</tspan></text>
  <text x="69" y="26.5" class="mono" font-size="10.4" font-weight="500" fill="{c['MUTED']}" letter-spacing="1.2">EDITION 2026  ·  HANOI, VN  ·  21°01'N 105°51'E</text>

  <!-- Live status pill -->
  <rect x="622" y="11" width="222" height="24" rx="12" fill="{c['OK_BG']}" stroke="{c['OK_BORDER']}" stroke-width="1"/>
  <circle class="ring" cx="636" cy="23" r="4.5" fill="{c['OK']}"/>
  <circle class="led" cx="636" cy="23" r="3" fill="{c['OK']}"/>
  <text x="648" y="26.5" class="mono" font-size="9.8" font-weight="600" fill="{c['OK']}" letter-spacing="0.85">AVAILABLE FOR SELECT WORK</text>

  <!-- Left editorial headline -->
  <rect x="38" y="84" width="26" height="2.2" rx="1" fill="{c['ACCENT']}"/>
  <text x="74" y="89" class="mono" font-size="11" font-weight="600" fill="{c['ACCENT']}" letter-spacing="2.3">PRINCIPAL SYSTEMS &amp; PRODUCT ENGINEER</text>

  <text x="35" y="162" font-size="72" font-weight="800" fill="{c['INK']}" letter-spacing="-3.2">penguy<tspan fill="{c['ACCENT']}">.</tspan></text>

  <text x="38" y="204" class="serif" font-size="19" font-style="italic" fill="{c['INK']}">Engineering the entire vertical slice —</text>
  <text x="38" y="232" font-size="14.8" font-weight="400" fill="{c['INK2']}">from distributed kernels &amp; autonomous AI engines</text>
  <text x="38" y="254" font-size="14.8" font-weight="400" fill="{c['INK2']}">to tactile interfaces across web, desktop, and mobile.</text>

  <!-- Pillar strip -->
  {''.join(pillar_parts)}

  <!-- Right System Manifest card -->
  <rect x="524.5" y="72.5" width="319" height="250" rx="12" fill="{c['SURFACE2']}" stroke="{c['BORDER_HI']}" stroke-width="1"/>
  <path d="M524.5 106.5h319" stroke="{c['BORDER']}" stroke-width="1"/>
  <rect x="544" y="85" width="7" height="7" rx="1.8" fill="{c['ACCENT']}"/>
  <text x="559" y="92.5" class="mono" font-size="10.2" font-weight="700" fill="{c['INK2']}" letter-spacing="1.4">MANIFEST // KDY74.SPEC</text>
  <text x="826" y="92.5" class="mono" font-size="10" fill="{c['MUTED']}" text-anchor="end">REV 26.12</text>
  {''.join(manifest_parts)}
</g>

<!-- Outer precision frame + top accent edge -->
<rect x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="16" stroke="{c['BORDER']}" stroke-width="1"/>
<line x1="24" y1="0.8" x2="260" y2="0.8" stroke="url(#top-sheen)" stroke-width="1.5"/>
{corner_marks(W, h, 14, c['FAINT'])}
"""
    return svg_wrap(W, h, body, extra_css=css, title="penguy. — Principal Systems & Product Engineer")


# ── SECTION DIVIDERS ──────────────────────────────────────────────────────────
SECTIONS = [
    ("01", "Core Capabilities", "full-spectrum ownership across the entire vertical slice"),
    ("02", "System Architecture", "anatomy of a modern full-stack AI platform"),
    ("03", "Selected Systems", "flagship engines, platforms & products"),
    ("04", "Technical Matrix", "languages, runtimes, interfaces & infrastructure"),
    ("05", "Engineering Principles", "standards that hold when complexity compounds"),
    ("06", "Signal & Contact", "open to ambitious problems & select collaborations"),
]


def build_section(num: str, title: str, subtitle: str, c: dict[str, str]) -> str:
    h = 56
    body = f"""
<line x1="0" y1="6.5" x2="{W}" y2="6.5" stroke="{c['BORDER']}" stroke-width="1"/>
<rect x="0" y="5.5" width="38" height="2.2" rx="1" fill="{c['ACCENT']}"/>

<rect x="0.5" y="21.5" width="30" height="22" rx="5" fill="{c['ACCENT_BG']}" stroke="{c['ACCENT_BORDER']}" stroke-width="1"/>
<text x="15.5" y="36" class="mono" font-size="10.8" font-weight="700" fill="{c['ACCENT']}" text-anchor="middle">{num}</text>

<text x="42" y="39" font-size="20" font-weight="700" fill="{c['INK']}" letter-spacing="-0.4">{t(title)}</text>
<text x="{W}" y="37" class="mono" font-size="11.2" fill="{c['MUTED']}" text-anchor="end">{t(subtitle)}</text>
"""
    return svg_wrap(W, h, body, title=f"{num} {title}")


# ── 01. CAPABILITIES PLATE ────────────────────────────────────────────────────
ICONS = {
    "systems": (
        '<rect x="3" y="3" width="7" height="7" rx="1.5"/>'
        '<rect x="14" y="3" width="7" height="7" rx="1.5"/>'
        '<rect x="14" y="14" width="7" height="7" rx="1.5"/>'
        '<rect x="3" y="14" width="7" height="7" rx="1.5"/>'
        '<path d="M10 6.5h4M17.5 10v4M10 17.5h4M6.5 10v4" opacity="0.7"/>'
    ),
    "ai": (
        '<path d="M12 2.5c.7 4.8 3 7.1 7.8 7.8-4.8.7-7.1 3-7.8 7.8-.7-4.8-3-7.1-7.8-7.8 4.8-.7 7.1-3 7.8-7.8Z"/>'
        '<circle cx="19" cy="18.5" r="2.2"/>'
    ),
    "design": (
        '<rect x="2.5" y="4" width="14" height="10.5" rx="2"/>'
        '<path d="M6.5 18.5h6M9.5 14.5v4"/>'
        '<rect x="16" y="9.5" width="5.5" height="10.5" rx="1.5"/>'
    ),
    "shield": (
        '<path d="M12 2.5 4.2 5.4v5.8c0 4.9 3.3 8.5 7.8 10.1 4.5-1.6 7.8-5.2 7.8-10.1V5.4L12 2.5Z"/>'
        '<path d="m8.8 12 2.2 2.2 4.4-4.6"/>'
    ),
}

CAPABILITIES = [
    (
        "01",
        "systems",
        "Distributed Systems & Backend",
        "High-throughput engines built to stay calm under load",
        [
            "Event-driven APIs, modular monoliths & Rust/Go cores",
            "CRDT offline sync, idempotent queues & sub-20ms p99",
            "PostgreSQL/ClickHouse tuning & zero-downtime schemas",
        ],
        ["Rust", "Go", "NestJS", "PostgreSQL", "Kafka"],
        "ACCENT",
    ),
    (
        "02",
        "ai",
        "Applied AI & Autonomous Agents",
        "Production intelligence — verifiable, fast & guarded",
        [
            "Multi-agent DAG orchestration, MCP & structured tools",
            "Hybrid vector/graph RAG with strict latency budgets",
            "Sandboxed execution & CI-gated deterministic evals",
        ],
        ["Agents", "MCP", "Hybrid RAG", "Evals", "Python"],
        "TECH",
    ),
    (
        "03",
        "design",
        "Product & Design Engineering",
        "Tactile 60/120fps craft across every user surface",
        [
            "Next.js interfaces, design systems & fluid motion",
            "Native desktop in Rust/Tauri v2 & WebGPU graphics",
            "Cross-platform mobile with Flutter, SwiftUI & haptics",
        ],
        ["Next.js", "Tauri", "SwiftUI", "Flutter", "WebGPU"],
        "TECH",
    ),
    (
        "04",
        "shield",
        "Security, Cloud & Delivery",
        "Zero-trust foundations & boringly reliable releases",
        [
            "Multi-tenant isolation, OIDC/Passkeys & Zanzibar ReBAC",
            "Tamper-evident audit ledgers & defense-in-depth policy",
            "Kubernetes, Terraform IaC, OpenTelemetry & strict CI",
        ],
        ["OIDC", "ReBAC", "K8s", "Terraform", "OTel"],
        "ACCENT",
    ),
]

ENVELOPE = [
    ("VERTICAL SLICE", "Design → Code → Cloud"),
    ("ARCHITECTURE", "Type-Safe & Observable"),
    ("SHIP CADENCE", "Spec to Prod in Days"),
    ("QUALITY BAR", "Zero Unverified Claims"),
]


def build_capabilities(c: dict[str, str]) -> str:
    cw, ch, gap = 431, 206, 18
    parts = []

    for i, (idx, ic, title, tagline, bullets, chips, tone) in enumerate(CAPABILITIES):
        x = (i % 2) * (cw + gap) + 0.5
        y = (i // 2) * (ch + gap) + 0.5
        accent = c[tone]

        bullet_svg = []
        for j, b in enumerate(bullets):
            by = y + 96 + j * 23
            bullet_svg.append(
                f'<rect x="{x + 24}" y="{by - 5}" width="6" height="1.8" rx="0.9" fill="{accent}"/>'
                f'<text x="{x + 39}" y="{by}" font-size="12.5" fill="{c["INK2"]}">{t(b)}</text>'
            )

        parts.append(
            f'<g>'
            f'<rect x="{x}" y="{y}" width="{cw - 1}" height="{ch - 1}" rx="14" '
            f'fill="{c["SURFACE"]}" stroke="{c["BORDER"]}" stroke-width="1"/>'
            # Icon box
            f'<rect x="{x + 22}" y="{y + 22}" width="38" height="38" rx="10" '
            f'fill="{c["SURFACE2"]}" stroke="{c["BORDER_HI"]}" stroke-width="1"/>'
            f'<g transform="translate({x + 30.5} {y + 30.5}) scale(0.88)" '
            f'stroke="{accent}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">'
            f'{ICONS[ic]}</g>'
            # Corner index
            f'<text x="{x + cw - 22}" y="{y + 36}" class="mono" font-size="10.5" '
            f'font-weight="600" fill="{c["FAINT"]}" text-anchor="end">{idx}</text>'
            # Heading & subtitle
            f'<text x="{x + 73}" y="{y + 39}" font-size="15.5" font-weight="700" fill="{c["INK"]}">{t(title)}</text>'
            f'<text x="{x + 73}" y="{y + 57}" font-size="12" fill="{c["MUTED"]}">{t(tagline)}</text>'
            # Bullets
            f'{"".join(bullet_svg)}'
            # Chips
            f'{chip_row(x + 22, y + ch - 41, chips, c, gap=6.5, height=22, font_size=10.2)}'
            f'</g>'
        )

    # Bottom Operating Envelope rail
    y0 = 2 * (ch + gap) + 0.5
    rh = 76
    parts.append(
        f'<rect x="0.5" y="{y0}" width="{W - 1}" height="{rh - 1}" rx="14" '
        f'fill="{c["SURFACE"]}" stroke="{c["BORDER"]}" stroke-width="1"/>'
    )
    col_w = (W - 48) / 4
    for k, (label, val) in enumerate(ENVELOPE):
        ex = 24 + k * col_w
        if k > 0:
            parts.append(
                f'<line x1="{ex - 10:.1f}" y1="{y0 + 18}" x2="{ex - 10:.1f}" y2="{y0 + rh - 18}" '
                f'stroke="{c["BORDER"]}" stroke-width="1"/>'
            )
        bar_col = c["ACCENT"] if k % 2 == 0 else c["TECH"]
        parts.append(
            f'<rect x="{ex:.1f}" y="{y0 + 21}" width="2.4" height="33" rx="1.2" fill="{bar_col}"/>'
            f'<text x="{ex + 13:.1f}" y="{y0 + 33}" class="mono" font-size="10" font-weight="700" '
            f'fill="{c["MUTED"]}" letter-spacing="1.2">{t(label)}</text>'
            f'<text x="{ex + 13:.1f}" y="{y0 + 52}" font-size="13.5" font-weight="600" '
            f'fill="{c["INK"]}">{t(val)}</text>'
        )

    return svg_wrap(W, int(y0 + rh + 1), "\n".join(parts), title="Core Capabilities")


# ── 02. SYSTEM ARCHITECTURE TOPOLOGY (ANIMATED) ───────────────────────────────
ARCH_COLUMNS = [
    (
        "01 // SURFACES",
        "TECH",
        [
            ("Web Interfaces", "Next.js · Edge SSR · Motion"),
            ("Native Desktop", "Tauri v2 · Rust · WebGPU"),
            ("Mobile Clients", "SwiftUI · Flutter · Offline"),
        ],
    ),
    (
        "02 // EDGE & TRUST",
        "ACCENT",
        [
            ("Identity & Policy", "OIDC · Passkeys · ReBAC"),
            ("Sync & Gateway", "Rate Limit · WS · CRDT"),
            ("Audit & Guardrails", "Immutable Ledger · DLP"),
        ],
    ),
    (
        "03 // CORE & AI",
        "ACCENT",
        [
            ("Domain Services", "Rust · Go · NestJS Cores"),
            ("Agent Runtime", "DAG · MCP · Tool Sandbox"),
            ("Retrieval & Evals", "Hybrid RAG · CI Grading"),
        ],
    ),
    (
        "04 // DATA & OPS",
        "TECH",
        [
            ("Relational & Vec", "PostgreSQL · pgvector"),
            ("Streams & Cache", "Redis · Kafka · ClickHouse"),
            ("Observability", "OpenTelemetry · Traces"),
        ],
    ),
]


def build_architecture(c: dict[str, str]) -> str:
    h = 342
    col_w = 186
    col_gap = 28
    start_x = 26
    node_h = 56
    node_gap = 14
    top_y = 78

    css = (
        ".sig-a{stroke-dasharray:10 56;animation:flowA 2.6s linear infinite}"
        ".sig-b{stroke-dasharray:8 64;animation:flowB 3.2s linear infinite}"
        "@keyframes flowA{from{stroke-dashoffset:66}to{stroke-dashoffset:0}}"
        "@keyframes flowB{from{stroke-dashoffset:72}to{stroke-dashoffset:0}}"
    )

    parts = [
        f"""<defs>
  <clipPath id="arch-clip"><rect x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="16"/></clipPath>
  <pattern id="arch-grid" width="24" height="24" patternUnits="userSpaceOnUse">
    <path d="M24 0H0V24" fill="none" stroke="{c['GRID']}" stroke-width="0.8"/>
  </pattern>
</defs>
<g clip-path="url(#arch-clip)">
  <rect width="{W}" height="{h}" fill="{c['SURFACE']}"/>
  <rect width="{W}" height="{h}" fill="url(#arch-grid)" opacity="0.55"/>
  <rect x="0" y="0" width="{W}" height="44" fill="{c['SURFACE2']}" opacity="0.72"/>
  <line x1="0" y1="44.5" x2="{W}" y2="44.5" stroke="{c['BORDER']}" stroke-width="1"/>
  <text x="26" y="26.5" class="mono" font-size="10.5" font-weight="700" fill="{c['INK2']}" letter-spacing="1.4">SYSTEM TOPOLOGY // FULL-STACK AI PRODUCTION REFERENCE</text>
  <text x="{W - 26}" y="26.5" class="mono" font-size="10" fill="{c['MUTED']}" text-anchor="end">END-TO-END TRACED · ZERO TRUST</text>
"""
    ]

    # Orthogonal animated connector buses between adjacent columns
    bus_ys = [top_y + i * (node_h + node_gap) + node_h / 2 for i in range(3)]
    for col_idx in range(3):
        x1 = start_x + col_idx * (col_w + col_gap) + col_w
        x2 = x1 + col_gap
        xm = (x1 + x2) / 2

        # Vertical spine connecting the 3 rows inside the channel
        parts.append(
            f'<line x1="{xm:.1f}" y1="{bus_ys[0]:.1f}" x2="{xm:.1f}" y2="{bus_ys[2]:.1f}" '
            f'stroke="{c["BORDER_HI"]}" stroke-width="1.2"/>'
        )
        for r, by in enumerate(bus_ys):
            # Base horizontal tracks
            parts.append(
                f'<line x1="{x1}" y1="{by:.1f}" x2="{x2}" y2="{by:.1f}" '
                f'stroke="{c["BORDER_HI"]}" stroke-width="1.2"/>'
            )
            # Animated light packet
            sig_cls = "sig-a" if (col_idx + r) % 2 == 0 else "sig-b"
            sig_col = c["TECH"] if r == 0 else c["ACCENT"]
            parts.append(
                f'<line class="{sig_cls}" x1="{x1}" y1="{by:.1f}" x2="{x2}" y2="{by:.1f}" '
                f'stroke="{sig_col}" stroke-width="2" stroke-linecap="round"/>'
            )
            # Small arrowhead at destination edge
            parts.append(
                f'<path d="M{x2 - 5} {by - 3.2:.1f} L{x2 - 1} {by:.1f} L{x2 - 5} {by + 3.2:.1f}" '
                f'stroke="{sig_col}" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>'
            )
            # Junction dot on spine
            parts.append(f'<circle cx="{xm:.1f}" cy="{by:.1f}" r="2.1" fill="{c["BORDER_HI"]}"/>')

    # Columns & Nodes
    for col_idx, (col_title, tone, nodes) in enumerate(ARCH_COLUMNS):
        cx = start_x + col_idx * (col_w + col_gap)
        col_accent = c[tone]
        parts.append(
            f'<text x="{cx + 2}" y="66" class="mono" font-size="10" font-weight="700" '
            f'fill="{col_accent}" letter-spacing="1.2">{t(col_title)}</text>'
        )
        for r, (name, sub) in enumerate(nodes):
            ny = top_y + r * (node_h + node_gap)
            is_highlight = (col_idx == 2 and r == 1) or (col_idx == 1 and r == 0)
            stroke = c["ACCENT_BORDER"] if is_highlight else c["BORDER_HI"]
            dot_col = c["ACCENT"] if (col_idx in (1, 2)) else c["TECH"]
            parts.append(
                f'<rect x="{cx + 0.5}" y="{ny + 0.5}" width="{col_w - 1}" height="{node_h - 1}" rx="10" '
                f'fill="{c["SURFACE2"]}" stroke="{stroke}" stroke-width="1"/>'
                f'<circle cx="{cx + 15}" cy="{ny + 20}" r="3" fill="{dot_col}"/>'
                f'<text x="{cx + 25}" y="{ny + 24}" font-size="12.8" font-weight="700" fill="{c["INK"]}">{t(name)}</text>'
                f'<text x="{cx + 14}" y="{ny + 43}" class="mono" font-size="9.6" fill="{c["MUTED"]}">{t(sub)}</text>'
            )

    # Bottom Legend Strip
    ly = h - 38
    parts.append(
        f'<line x1="25" y1="{ly}" x2="{W - 25}" y2="{ly}" stroke="{c["BORDER"]}" stroke-width="1"/>'
        f'<line x1="26" y1="{ly + 20}" x2="46" y2="{ly + 20}" stroke="{c["TECH"]}" stroke-width="2" stroke-linecap="round"/>'
        f'<text x="54" y="{ly + 23.5}" class="mono" font-size="9.8" fill="{c["MUTED"]}">SYNC / REALTIME PATH</text>'
        f'<line x1="226" y1="{ly + 20}" x2="246" y2="{ly + 20}" stroke="{c["ACCENT"]}" stroke-width="2" stroke-linecap="round"/>'
        f'<text x="254" y="{ly + 23.5}" class="mono" font-size="9.8" fill="{c["MUTED"]}">AGENTIC / ASYNC EVENT BUS</text>'
        f'<circle cx="478" cy="{ly + 20}" r="3" fill="{c["OK"]}"/>'
        f'<text x="488" y="{ly + 23.5}" class="mono" font-size="9.8" fill="{c["MUTED"]}">OTEL DISTRIBUTED TRACING</text>'
        f'<text x="{W - 26}" y="{ly + 23.5}" class="mono" font-size="9.8" fill="{c["FAINT"]}" text-anchor="end">LATENCY BUDGET &lt; 20MS EDGE</text>'
        f'</g>'
        f'<rect x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="16" stroke="{c["BORDER"]}" stroke-width="1"/>'
        f'{corner_marks(W, h, 13, c["FAINT"])}'
    )

    return svg_wrap(W, h, "\n".join(parts), extra_css=css, title="System Architecture Topology")


# ── 03. SELECTED SYSTEMS (2x3 FLAGSHIP SHOWCASE) ──────────────────────────────
PROJECTS = [
    (
        "SYS-01",
        "AI WORKSPACE",
        "MULTI-AGENT",
        "Aether OS",
        "AI-native enterprise workspace embedding tool-calling agents,",
        "branching approval engines & verifiable human-in-the-loop audit.",
        "Next.js  ·  NestJS  ·  Rust  ·  PostgreSQL  ·  pgvector",
        "ACCENT",
    ),
    (
        "SYS-02",
        "DISTRIBUTED",
        "< 15MS P99",
        "VortexDB",
        "Local-first CRDT sync & replication engine in Rust & WASM,",
        "delivering conflict-free delta fan-out across edge regions.",
        "Rust  ·  WebAssembly  ·  SQLite  ·  Postgres  ·  WebSockets",
        "TECH",
    ),
    (
        "SYS-03",
        "CREATIVE TECH",
        "120FPS GPU",
        "Kinetix Studio",
        "GPU-accelerated native desktop prototyping & motion IDE",
        "exporting spring physics straight to React, SwiftUI & Flutter.",
        "Tauri v2  ·  Rust  ·  WebGPU  ·  WGSL  ·  TypeScript",
        "TECH",
    ),
    (
        "SYS-04",
        "SECURITY",
        "ZERO-TRUST",
        "Sentinel Mesh",
        "Programmable API policy gateway with Zanzibar-style ReBAC,",
        "OIDC/Passkeys auth & real-time OpenTelemetry flamegraphs.",
        "Go  ·  eBPF  ·  OIDC  ·  OpenTelemetry  ·  Kubernetes",
        "ACCENT",
    ),
    (
        "SYS-05",
        "MOBILE PRODUCT",
        "OFFLINE-FIRST",
        "Pulse",
        "Tactile iOS & Android athletic coaching companion with",
        "on-device AI periodization, haptic timers & HealthKit sync.",
        "Flutter  ·  SwiftUI  ·  CoreML  ·  SQLite  ·  Dart",
        "ACCENT",
    ),
    (
        "SYS-06",
        "AI INFRA",
        "CI-GATED",
        "Prism Eval",
        "Deterministic LLM evaluation suite tracking rubric accuracy,",
        "token cost budgets & prompt regressions on every PR.",
        "Python  ·  FastAPI  ·  ClickHouse  ·  MCP  ·  GH Actions",
        "TECH",
    ),
]


def build_projects(c: dict[str, str]) -> str:
    cw, ch, gap = 431, 184, 18
    parts = []
    for i, (code, cat, badge, name, l1, l2, stack_line, tone) in enumerate(PROJECTS):
        x = (i % 2) * (cw + gap) + 0.5
        y = (i // 2) * (ch + gap) + 0.5
        accent = c[tone]
        badge_bg = c["ACCENT_BG"] if tone == "ACCENT" else c["TECH_BG"]
        badge_bd = c["ACCENT_BORDER"] if tone == "ACCENT" else c["TECH_BORDER"]
        bw = round(len(badge) * 6.3 + 18)

        parts.append(
            f'<g>'
            f'<rect x="{x}" y="{y}" width="{cw - 1}" height="{ch - 1}" rx="14" '
            f'fill="{c["SURFACE"]}" stroke="{c["BORDER"]}" stroke-width="1"/>'
            # Top short accent tick
            f'<rect x="{x + 22}" y="{y}" width="32" height="2.4" rx="1.2" fill="{accent}"/>'
            # Top meta row
            f'<text x="{x + 22}" y="{y + 30}" class="mono" font-size="10.2" font-weight="700" '
            f'fill="{accent}" letter-spacing="1.1">{code}</text>'
            f'<text x="{x + 74}" y="{y + 30}" class="mono" font-size="10.2" '
            f'fill="{c["MUTED"]}" letter-spacing="1.0">·  {t(cat)}</text>'
            # Right metric pill
            f'<rect x="{x + cw - 22 - bw}" y="{y + 15}" width="{bw}" height="21" rx="5" '
            f'fill="{badge_bg}" stroke="{badge_bd}" stroke-width="1"/>'
            f'<text x="{x + cw - 22 - bw / 2:.1f}" y="{y + 29}" class="mono" font-size="9.5" '
            f'font-weight="700" fill="{accent}" text-anchor="middle" letter-spacing="0.6">{t(badge)}</text>'
            # Title & description
            f'<text x="{x + 22}" y="{y + 66}" font-size="18.5" font-weight="750" '
            f'fill="{c["INK"]}" letter-spacing="-0.3">{t(name)}</text>'
            f'<text x="{x + 22}" y="{y + 93}" font-size="12.6" fill="{c["INK2"]}">{t(l1)}</text>'
            f'<text x="{x + 22}" y="{y + 112}" font-size="12.6" fill="{c["INK2"]}">{t(l2)}</text>'
            # Footer stack line
            f'<line x1="{x + 22}" y1="{y + 138}" x2="{x + cw - 22}" y2="{y + 138}" '
            f'stroke="{c["BORDER"]}" stroke-width="1"/>'
            f'<text x="{x + 22}" y="{y + 161}" class="mono" font-size="10.4" fill="{c["MUTED"]}">{t(stack_line)}</text>'
            f'</g>'
        )

    total_h = 3 * ch + 2 * gap + 1
    return svg_wrap(W, total_h, "\n".join(parts), title="Selected Systems")


# ── 04. TECHNICAL MATRIX (SWISS LAYERED GRID) ─────────────────────────────────
# Trailing "*" marks primary daily driver (solid amber dot); others are production fluent (hollow dot).
STACK_LAYERS = [
    ("01", "Languages", ["TypeScript*", "Rust*", "Go*", "Python*", "Swift", "Dart", "SQL*", "WGSL"]),
    ("02", "Frontend & UI", ["React*", "Next.js*", "Tailwind*", "Motion", "WebGPU", "Vite", "Design Systems*"]),
    ("03", "Native & Mobile", ["Tauri v2*", "SwiftUI*", "Flutter*", "React Native", "WebAssembly*", "Electron"]),
    ("04", "Backend & Sync", ["NestJS*", "Node.js*", "FastAPI*", "gRPC", "GraphQL", "WebSockets*", "Kafka"]),
    ("05", "AI & Agents", ["Multi-Agent*", "MCP*", "Hybrid RAG*", "Tool Use*", "LLM Evals*", "PyTorch"]),
    ("06", "Data & Storage", ["PostgreSQL*", "pgvector*", "Redis*", "ClickHouse", "SQLite*", "Drizzle / Prisma"]),
    ("07", "Infra & Trust", ["Docker*", "Kubernetes*", "Terraform", "AWS / CF*", "OTel*", "OIDC / ReBAC*", "CI/CD"]),
]


def build_stack(c: dict[str, str]) -> str:
    row_h = 46
    top_pad = 14
    legend_h = 46
    h = top_pad + len(STACK_LAYERS) * row_h + legend_h
    parts = [
        f'<rect x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="14" '
        f'fill="{c["SURFACE"]}" stroke="{c["BORDER"]}" stroke-width="1"/>'
    ]

    for i, (idx, cat, items) in enumerate(STACK_LAYERS):
        y = top_pad + i * row_h
        if i > 0:
            parts.append(
                f'<line x1="24" y1="{y}" x2="{W - 24}" y2="{y}" stroke="{c["BORDER"]}" stroke-width="1"/>'
            )
        parts.append(
            f'<text x="26" y="{y + 27}" class="mono" font-size="10.2" font-weight="700" '
            f'fill="{c["FAINT"]}">{idx}</text>'
            f'<text x="52" y="{y + 27.5}" font-size="13.2" font-weight="650" '
            f'fill="{c["INK"]}">{t(cat)}</text>'
        )
        cx = 206.0
        for raw in items:
            primary = raw.endswith("*")
            lbl = raw[:-1] if primary else raw
            el, cw = mono_chip(cx, y + 11, lbl, c, primary=primary, dot=True, height=24, font_size=10.6)
            parts.append(el)
            cx += cw + 7.5

    # Bottom Legend
    ly = top_pad + len(STACK_LAYERS) * row_h
    parts.append(
        f'<line x1="24" y1="{ly}" x2="{W - 24}" y2="{ly}" stroke="{c["BORDER"]}" stroke-width="1"/>'
        f'<circle cx="32" cy="{ly + 23}" r="3" fill="{c["ACCENT"]}"/>'
        f'<text x="42" y="{ly + 26.5}" class="mono" font-size="10" font-weight="600" '
        f'fill="{c["MUTED"]}" letter-spacing="0.8">PRIMARY DAILY DRIVER</text>'
        f'<circle cx="206" cy="{ly + 23}" r="2.8" fill="none" stroke="{c["MUTED"]}" stroke-width="1.3"/>'
        f'<text x="216" y="{ly + 26.5}" class="mono" font-size="10" font-weight="500" '
        f'fill="{c["MUTED"]}" letter-spacing="0.8">PRODUCTION FLUENT</text>'
        f'<text x="{W - 26}" y="{ly + 26.5}" class="mono" font-size="10" '
        f'fill="{c["FAINT"]}" text-anchor="end">POLYGLOT · RIGHT TOOL PER CONSTRAINT</text>'
    )

    return svg_wrap(W, h, "\n".join(parts), title="Technical Matrix")


# ── 05. ENGINEERING PRINCIPLES (2x3 MONOGRAPH) ────────────────────────────────
PRINCIPLES = [
    (
        "01",
        "Vertical Ownership",
        "Architecture, UX craft, and production telemetry",
        "belong to the same coherent mental model.",
    ),
    (
        "02",
        "Taste Is Engineering",
        "Sub-frame latency, crisp typography, and calm",
        "defaults aren't polish — they are core reliability.",
    ),
    (
        "03",
        "Simplicity Under Load",
        "Start with boring, composable primitives; add",
        "distributed machinery only when benchmarks demand it.",
    ),
    (
        "04",
        "Evidence Over Opinions",
        "Every technical claim ships alongside a trace,",
        "a benchmark, a failing test, or a live prototype.",
    ),
    (
        "05",
        "Security by Construction",
        "Tenant isolation, least privilege, and tamper-",
        "evident audit trails begin at commit number one.",
    ),
    (
        "06",
        "Deterministic AI Systems",
        "Treat prompts, retrieval, and agents like code:",
        "versioned, sandboxed, and gated by automated evals.",
    ),
]


def build_principles(c: dict[str, str]) -> str:
    cw, ch, gap = 431, 102, 18
    parts = []
    for i, (idx, head, l1, l2) in enumerate(PRINCIPLES):
        x = (i % 2) * (cw + gap) + 0.5
        y = (i // 2) * (ch + gap) + 0.5
        parts.append(
            f'<g>'
            f'<rect x="{x}" y="{y}" width="{cw - 1}" height="{ch - 1}" rx="14" '
            f'fill="{c["SURFACE"]}" stroke="{c["BORDER"]}" stroke-width="1"/>'
            f'<rect x="{x + 22}" y="{y + 22}" width="26" height="22" rx="5" '
            f'fill="{c["SURFACE2"]}" stroke="{c["BORDER_HI"]}" stroke-width="1"/>'
            f'<text x="{x + 35}" y="{y + 36.5}" class="mono" font-size="10.4" font-weight="700" '
            f'fill="{c["ACCENT"]}" text-anchor="middle">{idx}</text>'
            f'<text x="{x + 59}" y="{y + 38}" font-size="15.2" font-weight="700" fill="{c["INK"]}">{t(head)}</text>'
            f'<text x="{x + 59}" y="{y + 62}" font-size="12.4" fill="{c["MUTED"]}">{t(l1)}</text>'
            f'<text x="{x + 59}" y="{y + 80}" font-size="12.4" fill="{c["MUTED"]}">{t(l2)}</text>'
            f'</g>'
        )
    h = 3 * ch + 2 * gap + 1
    return svg_wrap(W, h, "\n".join(parts), title="Engineering Principles")


# ── BESPOKE CTA PILLS ─────────────────────────────────────────────────────────
def build_cta_pill(label: str, sub: str, primary: bool, c: dict[str, str]) -> str:
    lbl_w = round(len(label) * 7.2)
    sub_w = round(len(sub) * 6.5)
    div_x = 27 + lbl_w + 11
    pw = div_x + 12 + sub_w + 15
    ph = 36
    bg = c["ACCENT_BG"] if primary else c["SURFACE2"]
    bd = c["ACCENT_BORDER"] if primary else c["BORDER_HI"]
    dot_col = c["ACCENT"] if primary else c["TECH"]
    lbl_col = c["ACCENT"] if primary else c["INK"]
    body = f"""
<rect x="0.5" y="0.5" width="{pw - 1}" height="{ph - 1}" rx="9" fill="{bg}" stroke="{bd}" stroke-width="1"/>
<circle cx="15.5" cy="{ph / 2}" r="2.8" fill="{dot_col}"/>
<text x="26" y="22" class="mono" font-size="10.6" font-weight="700" fill="{lbl_col}" letter-spacing="0.7">{t(label)}</text>
<line x1="{div_x}" y1="10" x2="{div_x}" y2="{ph - 10}" stroke="{bd}" stroke-width="1"/>
<text x="{div_x + 11}" y="22" class="mono" font-size="10.6" fill="{c['INK2']}">{t(sub)}</text>
"""
    return svg_wrap(pw, ph, body, title=f"{label} — {sub}")


# ── 06. COLOPHON / FOOTER PLATE ───────────────────────────────────────────────
def build_footer(c: dict[str, str]) -> str:
    h = 132
    body = f"""
<defs>
  <clipPath id="foot-clip"><rect x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="16"/></clipPath>
  <pattern id="foot-grid" width="20" height="20" patternUnits="userSpaceOnUse">
    <circle cx="1" cy="1" r="0.9" fill="{c['GRID']}"/>
  </pattern>
  <radialGradient id="foot-glow" cx="50%" cy="0%" r="65%">
    <stop offset="0%" stop-color="{c['ACCENT']}" stop-opacity="{c['GLOW_A_OP']}"/>
    <stop offset="100%" stop-color="{c['ACCENT']}" stop-opacity="0"/>
  </radialGradient>
</defs>

<g clip-path="url(#foot-clip)">
  <rect width="{W}" height="{h}" fill="{c['SURFACE']}"/>
  <rect width="{W}" height="{h}" fill="url(#foot-grid)" opacity="0.65"/>
  <rect width="{W}" height="{h}" fill="url(#foot-glow)"/>

  <!-- Top centered brass marker -->
  <rect x="{W / 2 - 22:.0f}" y="0" width="44" height="2.4" rx="1.2" fill="{c['ACCENT']}"/>

  <text x="{W / 2:.0f}" y="54" class="serif" font-size="22" font-style="italic" fill="{c['INK']}" text-anchor="middle">"Make the complex feel inevitable."</text>

  <line x1="250" y1="74" x2="630" y2="74" stroke="{c['BORDER']}" stroke-width="1"/>

  <text x="{W / 2:.0f}" y="100" class="mono" font-size="10.8" font-weight="600" fill="{c['MUTED']}" text-anchor="middle" letter-spacing="1.4">PENGUY<tspan fill="{c['ACCENT']}">.</tspan>   //   @KDY74   ·   HANOI, VIETNAM (UTC+7)   ·   SYSTEMS · AI · PRODUCT</text>
</g>
<rect x="0.5" y="0.5" width="{W - 1}" height="{h - 1}" rx="16" stroke="{c['BORDER']}" stroke-width="1"/>
{corner_marks(W, h, 13, c['FAINT'])}
"""
    return svg_wrap(W, h, body, title="penguy. — Colophon")


# ── BUILD & CACHE-BUST PIPELINE ───────────────────────────────────────────────
def write_svg(name: str, content: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(content, encoding="utf-8")


def bust_cache(readme_text: str) -> str:
    """Rename every SVG to <stem>.<sha1[:10]>.svg and rewrite README paths."""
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
        w = lambda base, content: write_svg(f"{base}-{theme_name}.svg", content)  # noqa: E731
        w("hero", build_hero(palette))
        for i, (num, title, sub) in enumerate(SECTIONS, start=1):
            w(f"section-{i}", build_section(num, title, sub, palette))
        w("capabilities", build_capabilities(palette))
        w("architecture", build_architecture(palette))
        w("projects", build_projects(palette))
        w("stack", build_stack(palette))
        w("principles", build_principles(palette))
        w("cta-email", build_cta_pill("EMAIL", "duycaduoc0704@gmail.com ↗", True, palette))
        w("cta-github", build_cta_pill("GITHUB", "@kdy74 ↗", False, palette))
        w("cta-repos", build_cta_pill("REPOSITORIES", "Explore Code ↗", False, palette))
        w("footer", build_footer(palette))

    readme = ROOT / "README.md"
    if readme.exists():
        readme.write_text(bust_cache(readme.read_text(encoding="utf-8")), encoding="utf-8")


if __name__ == "__main__":
    main()
