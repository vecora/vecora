"""Generate light/dark SVG cards for the vecora GitHub profile README."""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', Helvetica, Arial, sans-serif"

THEMES = {
    "light": {
        "bg": "#ffffff", "card": "#f8f6f2", "border": "#e7e0d5", "dot": "#eadfd0",
        "fg": "#1c1917", "muted": "#78716c", "faint": "#a8a29e",
        "g1": "#d97706", "g2": "#4f46e5",
        "pill": "#f5f2ed", "term": "#fcfbf9", "termbar": "#f3efe8",
    },
    "dark": {
        "bg": "#0d1117", "card": "#131922", "border": "#262d3a", "dot": "#1d2530",
        "fg": "#e6edf3", "muted": "#8b97a8", "faint": "#5b6678",
        "g1": "#fbbf24", "g2": "#818cf8",
        "pill": "#161d29", "term": "#11161f", "termbar": "#1b222e",
    },
}


def tw(text):
    return sum(12 if ord(c) > 127 else 7 for c in text)


def pill(x, y, label, t, mono=True):
    w = tw(label) + 24
    font = MONO if mono else SANS
    return (
        f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="22" rx="11" '
        f'fill="{t["pill"]}" stroke="{t["border"]}"/>'
        f'<text x="{x + w / 2:.1f}" y="{y + 15}" text-anchor="middle" '
        f'font-family="{font}" font-size="11" fill="{t["muted"]}">{escape(label)}</text>'
    ), x + w + 8


def shell(t, w, h, label, body, dots=False):
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">',
        "<defs>",
        f'<linearGradient id="g" x1="0" y1="0" x2="1" y2="0">'
        f'<stop offset="0" stop-color="{t["g1"]}"/><stop offset="1" stop-color="{t["g2"]}"/>'
        "</linearGradient>",
        f'<pattern id="dots" width="18" height="18" patternUnits="userSpaceOnUse">'
        f'<circle cx="1" cy="1" r="1" fill="{t["dot"]}"/></pattern>',
        "</defs>",
        f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="16" '
        f'fill="{t["bg"]}" stroke="{t["border"]}"/>',
        f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="16" '
        f'fill="url(#dots)" opacity="0.6"/>',
    ]
    out.extend(body)
    out.append("</svg>")
    return "\n".join(out) + "\n"


def hero(t, mode):
    body = [
        f'<text x="44" y="70" font-family="{MONO}" font-size="13" fill="{t["muted"]}">hi there, I\'m</text>',
        f'<text x="42" y="122" font-family="{SANS}" font-size="50" font-weight="700" '
        f'letter-spacing="-1.5" fill="{t["fg"]}">vecora</text>',
        f'<rect x="44" y="140" width="64" height="3" rx="1.5" fill="url(#g)"/>',
        f'<text x="44" y="178" font-family="{SANS}" font-size="18" font-weight="600" '
        f'fill="{t["fg"]}">Frontend Engineer <tspan fill="url(#g)">→ AI Engineer</tspan></text>',
        f'<text x="44" y="206" font-family="{SANS}" font-size="14" fill="{t["muted"]}">'
        "Building with direction, writing for humans.</text>",
    ]
    x = 44
    for label in ["TypeScript", "Node.js", "AI Agents", "VitePress", "Python"]:
        s, x = pill(x, 228, label, t)
        body.append(s)

    body.extend([
        f'<rect x="510" y="44" width="330" height="192" rx="12" '
        f'fill="{t["term"]}" stroke="{t["border"]}"/>',
        f'<rect x="511" y="45" width="328" height="30" rx="12" fill="{t["termbar"]}"/>',
        '<circle cx="530" cy="64" r="4.5" fill="#ff5f57"/>',
        '<circle cx="545" cy="64" r="4.5" fill="#febc2e"/>',
        '<circle cx="560" cy="64" r="4.5" fill="#28c840"/>',
        f'<text x="824" y="68" text-anchor="end" font-family="{MONO}" font-size="11" '
        f'fill="{t["faint"]}">~/vecora</text>',
        f'<text x="534" y="98" font-family="{MONO}" font-size="13" fill="{t["g1"]}">$</text>'
        f'<text x="550" y="98" font-family="{MONO}" font-size="13" fill="{t["fg"]}">whoami</text>'
        f'<text x="550" y="118" font-family="{MONO}" font-size="13" fill="{t["muted"]}">Lance Lin / vecora</text>',
        f'<text x="534" y="138" font-family="{MONO}" font-size="13" fill="{t["g1"]}">$</text>'
        f'<text x="550" y="138" font-family="{MONO}" font-size="13" fill="{t["fg"]}">cat now.txt</text>'
        f'<text x="550" y="158" font-family="{MONO}" font-size="13" fill="{t["muted"]}">agent skills, dev tooling,</text>'
        f'<text x="550" y="178" font-family="{MONO}" font-size="13" fill="{t["muted"]}">and technical writing</text>',
        f'<text x="534" y="198" font-family="{MONO}" font-size="13" fill="{t["g1"]}">$</text>'
        f'<text x="550" y="198" font-family="{MONO}" font-size="13" fill="{t["fg"]}">status</text>'
        f'<text x="550" y="218" font-family="{MONO}" font-size="13" fill="{t["muted"]}">shipping with direction</text>',
        f'<rect x="736" y="207" width="8" height="14" fill="{t["g1"]}">'
        '<animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/></rect>',
    ])
    return shell(t, 880, 280, "vecora, Frontend Engineer to AI Engineer", body)


def skills(t, mode):
    body = [
        f'<text x="32" y="44" font-family="{MONO}" font-size="11" letter-spacing="1" '
        f'fill="{t["g1"]}">WHAT I WORK ON</text>',
    ]
    items = [
        (32, 78, "AI Agent Engineering", "Agent skills · CLI · verifiable workflows"),
        (452, 78, "Technical Writing", "Guides · source dives · localized docs"),
        (32, 140, "Frontend & Full-Stack", "TypeScript · Next.js · VitePress"),
        (452, 140, "Continuous Learning", "Chip architecture · English · essays"),
    ]
    for x, y, title, desc in items:
        body.append(
            f'<text x="{x}" y="{y}" font-family="{SANS}" font-size="15" font-weight="700" '
            f'fill="{t["fg"]}">{escape(title)}</text>'
            f'<text x="{x}" y="{y + 22}" font-family="{SANS}" font-size="13" '
            f'fill="{t["muted"]}">{escape(desc)}</text>'
        )
    body.append(f'<line x1="32" y1="180" x2="848" y2="180" stroke="{t["border"]}"/>')
    body.append(
        f'<text x="32" y="208" font-family="{MONO}" font-size="11" letter-spacing="1" '
        f'fill="{t["g1"]}">STACK</text>'
        f'<text x="848" y="208" text-anchor="end" font-family="{SANS}" font-size="11" '
        f'fill="{t["faint"]}">tools I reach for most</text>'
    )
    x = 32
    for label in ["TypeScript", "JavaScript", "Python", "Node.js", "Next.js", "VitePress", "Astro", "pnpm"]:
        s, x = pill(x, 222, label, t)
        body.append(s)
    body.append(
        f'<text x="32" y="276" font-family="{SANS}" font-size="12" fill="{t["muted"]}">'
        "Currently exploring: vector search · agent skills · local-first developer tooling</text>"
    )
    return shell(t, 880, 300, "What vecora works on and uses", body)


def projects(t, mode):
    body = [
        f'<text x="32" y="44" font-family="{MONO}" font-size="11" letter-spacing="1" '
        f'fill="{t["g1"]}">SELECTED PROJECTS</text>'
    ]
    cards = [
        (32, 64, "skills-cn", "★ 9", "Open agent skills tool with CN mirror", "npx skills-cn"),
        (452, 64, "ai-agent-developer-guide", "", "Practical guide to verifiable AI agents", "verifiable · reviewable · rollback-safe"),
        (32, 176, "chip-from-zero", "", "From one transistor to modern AI compute", "Chinese-language chip primer"),
        (452, 176, "speak_english", "", "English learning notes & recitation", "VitePress docs"),
    ]
    for x, y, name, stars, desc, note in cards:
        body.append(
            f'<rect x="{x}" y="{y}" width="396" height="100" rx="10" '
            f'fill="{t["card"]}" stroke="{t["border"]}"/>'
            f'<rect x="{x}" y="{y + 14}" width="3" height="72" rx="1.5" fill="url(#g)"/>'
            f'<text x="{x + 16}" y="{y + 32}" font-family="{MONO}" font-size="14" '
            f'font-weight="600" fill="{t["fg"]}">{escape(name)}</text>'
        )
        if stars:
            body.append(
                f'<text x="{x + 380}" y="{y + 32}" text-anchor="end" font-family="{MONO}" '
                f'font-size="12" fill="{t["g1"]}">{stars}</text>'
            )
        body.append(
            f'<text x="{x + 16}" y="{y + 58}" font-family="{SANS}" font-size="13" '
            f'fill="{t["muted"]}">{escape(desc)}</text>'
            f'<text x="{x + 16}" y="{y + 80}" font-family="{MONO}" font-size="11" '
            f'fill="{t["faint"]}">{escape(note)}</text>'
        )
    body.append(
        f'<text x="32" y="306" font-family="{MONO}" font-size="11" '
        f'fill="{t["muted"]}">→ more at github.com/vecora</text>'
    )
    return shell(t, 880, 328, "Selected projects by vecora", body)


def main():
    if not ASSETS.is_dir():
        ASSETS.mkdir()
    for mode, t in THEMES.items():
        (ASSETS / f"hero-{mode}.svg").write_text(hero(t, mode), encoding="utf-8")
        (ASSETS / f"skills-{mode}.svg").write_text(skills(t, mode), encoding="utf-8")
        (ASSETS / f"projects-{mode}.svg").write_text(projects(t, mode), encoding="utf-8")


if __name__ == "__main__":
    main()
