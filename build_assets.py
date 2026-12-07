"""Generate every animated asset on the profile: the banner and four project cards.

Pure SMIL (<animate>, <animateTransform>, <set>). GitHub's markdown pipeline strips
<style> blocks and @keyframes, so no CSS is used; every motion is a declarative SMIL
element nested inside the node it animates.

Each asset is a self-contained dark card on a transparent surround. That is deliberate:
prefers-color-scheme inside a <picture> follows the operating system, not GitHub's own
theme toggle, so a light/dark pair renders the wrong variant for anyone whose OS and
GitHub themes disagree. One dark card is correct under both.

Every card animates what its project actually does, rather than decorating it.

    python build_assets.py
"""

from pathlib import Path

# ---------------------------------------------------------------- palette
BG       = "#0D1117"   # card surface
EDGE     = "#1F2937"   # card border
GRID     = "#161D27"
INK      = "#E6EDF3"
MUTED    = "#8B949E"
DIM      = "#6E7681"
TEAL     = "#2DD4BF"
VIOLET   = "#A78BFA"
AMBER    = "#FBBF24"
ROSE     = "#FB7185"

MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
SANS = "-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif"


def svg(w, h, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'width="{w}" height="{h}" role="img" aria-label="{label}">\n{body}\n</svg>\n')


def card_frame(w, h, r=14):
    return (f'<rect x="0.75" y="0.75" width="{w-1.5}" height="{h-1.5}" rx="{r}" '
            f'fill="{BG}" stroke="{EDGE}" stroke-width="1.5"/>')


# ================================================================ banner
BW, BH = 900, 300
SERIES = [
    (46, 236, 5), (112, 225, 7), (178, 231, 9), (244, 210, 11),
    (310, 216, 13), (376, 194, 16), (442, 201, 19), (508, 182, 23),
    (574, 189, 28), (640, 171, 33), (706, 163, 40), (772, 154, 48),
    (846, 148, 57),
]
SPLIT = 640


def pts(p):
    return "M " + " L ".join(f"{x} {y}" for x, y in p)


def banner():
    solid = [(x, y) for x, y, _ in SERIES if x <= SPLIT]
    dashed = [(x, y) for x, y, _ in SERIES if x >= SPLIT]
    upper = [(x, y - w) for x, y, w in SERIES]
    lower = [(x, y + w) for x, y, w in SERIES]
    band = pts(upper) + " L " + " L ".join(f"{x} {y}" for x, y in reversed(lower)) + " Z"

    grid = "".join(f'<line x1="{x}" y1="92" x2="{x}" y2="264" stroke="{GRID}" stroke-width="1"/>'
                   for x in range(112, 847, 66))
    grid += "".join(f'<line x1="46" y1="{y}" x2="846" y2="{y}" stroke="{GRID}" stroke-width="1"/>'
                    for y in (116, 154, 192, 230))

    dots = ""
    for i, (x, y) in enumerate(solid):
        b = 1.0 + i * 0.26
        dots += (f'<circle cx="{x}" cy="{y}" r="3.4" fill="{BG}" stroke="{TEAL}" '
                 f'stroke-width="2" opacity="0">'
                 f'<animate attributeName="opacity" values="0;1" dur="0.3s" begin="{b:.2f}s" fill="freeze"/>'
                 f'<animate attributeName="r" values="7;3.4" dur="0.45s" begin="{b:.2f}s" fill="freeze"/></circle>')

    body = f'''  <defs>
    <linearGradient id="bandfill" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{TEAL}" stop-opacity="0.05"/>
      <stop offset="0.62" stop-color="{TEAL}" stop-opacity="0.15"/>
      <stop offset="1" stop-color="{AMBER}" stop-opacity="0.18"/>
    </linearGradient>
    <linearGradient id="sweep" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{TEAL}" stop-opacity="0"/>
      <stop offset="0.5" stop-color="{TEAL}" stop-opacity="0.5"/>
      <stop offset="1" stop-color="{TEAL}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="edgefade" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#fff" stop-opacity="1"/>
      <stop offset="0.85" stop-color="#fff" stop-opacity="1"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <mask id="softedge"><rect width="{BW}" height="{BH}" fill="url(#edgefade)"/></mask>
    <clipPath id="plot"><rect x="40" y="86" width="812" height="186"/></clipPath>
    <clipPath id="wipe"><rect x="40" y="84" width="0" height="190">
      <animate attributeName="width" values="0;816" dur="2.4s" begin="0.6s" fill="freeze"
               calcMode="spline" keyTimes="0;1" keySplines="0.25 0.1 0.25 1"/>
    </rect></clipPath>
    <clipPath id="nameclip"><rect x="46" y="32" width="0" height="46">
      <animate attributeName="width" values="0;620" dur="1s" begin="0.15s" fill="freeze"/>
    </rect></clipPath>
    <clipPath id="subclip"><rect x="46" y="70" width="0" height="26">
      <animate attributeName="width" values="0;430" dur="0.8s" begin="0.8s" fill="freeze"/>
    </rect></clipPath>
  </defs>

  {card_frame(BW, BH, 16)}
  <g clip-path="url(#plot)">{grid}</g>
  <line x1="46" y1="264" x2="846" y2="264" stroke="{EDGE}" stroke-width="1.5"/>

  <g clip-path="url(#plot)" mask="url(#softedge)">
    <g clip-path="url(#wipe)">
      <path d="{band}" fill="url(#bandfill)"/>
      <path d="{pts(upper)}" fill="none" stroke="{TEAL}" stroke-width="1" opacity="0.35"/>
      <path d="{pts(lower)}" fill="none" stroke="{TEAL}" stroke-width="1" opacity="0.35"/>
    </g>
  </g>

  <path d="{pts(solid)}" fill="none" stroke="{TEAL}" stroke-width="2.6" stroke-linecap="round"
        stroke-linejoin="round" pathLength="1000" stroke-dasharray="1000" stroke-dashoffset="1000">
    <animate attributeName="stroke-dashoffset" values="1000;0" dur="2.1s" begin="0.6s"
             fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="0.25 0.1 0.25 1"/>
  </path>
  <path d="{pts(dashed)}" mask="url(#softedge)" fill="none" stroke="{DIM}" stroke-width="2"
        stroke-linecap="round" stroke-dasharray="2 7" opacity="0">
    <animate attributeName="opacity" values="0;0.95" dur="0.8s" begin="2.6s" fill="freeze"/>
  </path>
  {dots}

  <g opacity="0">
    <animate attributeName="opacity" values="0;1" dur="0.5s" begin="2.8s" fill="freeze"/>
    <line x1="{SPLIT}" y1="102" x2="{SPLIT}" y2="264" stroke="{AMBER}" stroke-width="1.2"
          stroke-dasharray="3 5" opacity="0.7"/>
    <circle cx="{SPLIT}" cy="171" r="5" fill="{AMBER}"/>
    <circle cx="{SPLIT}" cy="171" r="5" fill="none" stroke="{AMBER}" stroke-width="1.5">
      <animate attributeName="r" values="5;18" dur="2.4s" begin="3.1s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.9;0" dur="2.4s" begin="3.1s" repeatCount="indefinite"/>
    </circle>
    <text x="{SPLIT + 14}" y="119" fill="{AMBER}" font-size="11.5" letter-spacing="1.6" font-family="{MONO}">ABSTAINS</text>
    <text x="{SPLIT + 14}" y="135" fill="{MUTED}" font-size="10.5" font-family="{MONO}">evidence too thin to claim</text>
  </g>

  <g clip-path="url(#plot)">
    <rect x="-150" y="86" width="150" height="186" fill="url(#sweep)" opacity="0.75">
      <animate attributeName="x" values="-150;900" dur="4.6s" begin="3s" repeatCount="indefinite"/>
    </rect>
  </g>

  <g clip-path="url(#nameclip)">
    <text x="46" y="66" fill="{INK}" font-size="36" font-weight="700" letter-spacing="-0.4"
          font-family="{SANS}">TREVOR ANJEYO VUHYAH</text>
  </g>
  <g clip-path="url(#subclip)">
    <text x="48" y="90" fill="{TEAL}" font-size="12.5" letter-spacing="3.2"
          font-family="{MONO}">DATA SCIENTIST &#183; ML ENGINEER</text>
  </g>

  <text x="846" y="54" text-anchor="end" fill="{MUTED}" font-size="12.5" font-family="{MONO}" opacity="0">
    <animate attributeName="opacity" values="0;1" dur="0.9s" begin="1.6s" fill="freeze"/>
    models that know when they don&#8217;t know</text>
  <text x="846" y="72" text-anchor="end" fill="{DIM}" font-size="10.5" letter-spacing="1.2"
        font-family="{MONO}" opacity="0">
    <animate attributeName="opacity" values="0;1" dur="0.9s" begin="2s" fill="freeze"/>
    NAIROBI &#183; MSc DATA SCIENCE</text>
  <text x="46" y="286" fill="{DIM}" font-size="10" letter-spacing="1.1" font-family="{MONO}" opacity="0">
    <animate attributeName="opacity" values="0;1" dur="1s" begin="3.3s" fill="freeze"/>
    forecast horizon &#8594;</text>
  <text x="846" y="286" text-anchor="end" fill="{DIM}" font-size="10" letter-spacing="1.1"
        font-family="{MONO}" opacity="0">
    <animate attributeName="opacity" values="0;1" dur="1s" begin="3.3s" fill="freeze"/>
    &#8592; 95% interval widens</text>'''
    return svg(BW, BH, body, "Trevor Anjeyo Vuhyah, Data Scientist and ML Engineer. A forecast "
                             "line is drawn inside a widening uncertainty band; past the point "
                             "where the band is too wide to claim anything, the model abstains.")


# ================================================================ project cards
CW, CH = 440, 210


def head(title, sub, accent):
    return (f'<text x="22" y="34" fill="{INK}" font-size="16.5" font-weight="700" '
            f'font-family="{SANS}">{title}</text>'
            f'<text x="22" y="53" fill="{accent}" font-size="10.5" letter-spacing="1.5" '
            f'font-family="{MONO}">{sub}</text>')


def metric(text, accent, y=193):
    return (f'<text x="22" y="{y}" fill="{accent}" font-size="11.5" font-weight="700" '
            f'font-family="{MONO}" opacity="0">'
            f'<animate attributeName="opacity" values="0;1" dur="0.7s" begin="2.4s" fill="freeze"/>'
            f'{text}</text>')


def card_bluff():
    """Token probabilities look confident; the hidden-state probe fires anyway; the gate shuts."""
    bars = ""
    heights = [26, 34, 22, 38, 30, 20, 33]
    for i, h in enumerate(heights):
        x = 24 + i * 26
        bars += (f'<rect x="{x}" y="{140 - h}" width="15" height="0" rx="2" fill="{TEAL}" opacity="0.75">'
                 f'<animate attributeName="height" values="0;{h}" dur="0.5s" begin="{0.4 + i*0.09:.2f}s" fill="freeze"/>'
                 f'<animate attributeName="y" values="140;{140-h}" dur="0.5s" begin="{0.4 + i*0.09:.2f}s" fill="freeze"/></rect>')

    probe = "M 232 120 L 258 118 L 284 122 L 310 117 L 336 60 L 362 112 L 390 116 L 416 114"
    return svg(CW, CH, f'''  {card_frame(CW, CH)}
  {head("bluff-detector", "DOES THE MODEL KNOW IT IS BLUFFING?", VIOLET)}
  <line x1="22" y1="140" x2="202" y2="140" stroke="{EDGE}" stroke-width="1.2"/>
  <text x="22" y="156" fill="{DIM}" font-size="9" letter-spacing="1" font-family="{MONO}">SAID &#183; looks confident</text>
  {bars}
  <line x1="214" y1="64" x2="214" y2="158" stroke="{EDGE}" stroke-width="1.2"/>
  <text x="232" y="156" fill="{DIM}" font-size="9" letter-spacing="1" font-family="{MONO}">KNEW &#183; probe fires</text>
  <path d="{probe}" fill="none" stroke="{ROSE}" stroke-width="2.2" stroke-linecap="round"
        stroke-linejoin="round" pathLength="1000" stroke-dasharray="1000" stroke-dashoffset="1000">
    <animate attributeName="stroke-dashoffset" values="1000;0" dur="1.5s" begin="1.2s" fill="freeze"/>
  </path>
  <circle cx="336" cy="60" r="4" fill="{ROSE}" opacity="0">
    <animate attributeName="opacity" values="0;1" dur="0.3s" begin="2.1s" fill="freeze"/></circle>
  <circle cx="336" cy="60" r="4" fill="none" stroke="{ROSE}" stroke-width="1.4" opacity="0">
    <animate attributeName="opacity" values="0;0.9;0" dur="2.2s" begin="2.3s" repeatCount="indefinite"/>
    <animate attributeName="r" values="4;16" dur="2.2s" begin="2.3s" repeatCount="indefinite"/></circle>
  <text x="348" y="52" fill="{ROSE}" font-size="9.5" font-family="{MONO}" opacity="0">
    <animate attributeName="opacity" values="0;1" dur="0.4s" begin="2.2s" fill="freeze"/>P(wrong)=1.00</text>
  <rect x="22" y="168" width="396" height="1" fill="{EDGE}"/>
  {metric("0.175 AUROC verbalisation gap &#183; gate withholds the answer", VIOLET)}''',
               "bluff-detector: token probabilities look confident while the hidden-state probe "
               "spikes, and the gate withholds the answer.")


def card_acumen():
    """Points scatter, then settle onto the calibration diagonal."""
    import random
    rng = random.Random(7)
    pts_ = [(0.08, 0.14), (0.2, 0.17), (0.32, 0.36), (0.44, 0.41), (0.56, 0.58),
            (0.68, 0.64), (0.78, 0.81), (0.9, 0.87)]
    x0, y0, s = 232, 146, 86
    dots = ""
    for i, (px, py) in enumerate(pts_):
        cx, cy = x0 + px * s, y0 - py * s
        jx, jy = cx + rng.uniform(-22, 22), cy + rng.uniform(-24, 24)
        b = 0.8 + i * 0.12
        dots += (f'<circle cx="{jx:.1f}" cy="{jy:.1f}" r="3.6" fill="{TEAL}" opacity="0">'
                 f'<animate attributeName="opacity" values="0;0.95" dur="0.3s" begin="{b:.2f}s" fill="freeze"/>'
                 f'<animate attributeName="cx" values="{jx:.1f};{cx:.1f}" dur="1.1s" begin="{b+0.5:.2f}s" fill="freeze"'
                 f' calcMode="spline" keyTimes="0;1" keySplines="0.3 0 0.2 1"/>'
                 f'<animate attributeName="cy" values="{jy:.1f};{cy:.1f}" dur="1.1s" begin="{b+0.5:.2f}s" fill="freeze"'
                 f' calcMode="spline" keyTimes="0;1" keySplines="0.3 0 0.2 1"/></circle>')

    wards = ""
    for i in range(5):
        for j in range(4):
            wx, wy = 28 + i * 19, 64 + j * 18
            wards += (f'<rect x="{wx}" y="{wy}" width="14" height="14" rx="2.5" fill="{EDGE}">'
                      f'<animate attributeName="fill" values="{EDGE};{TEAL};{EDGE}" dur="3.4s"'
                      f' begin="{(i*4+j)*0.17:.2f}s" repeatCount="indefinite"/></rect>')

    return svg(CW, CH, f'''  {card_frame(CW, CH)}
  {head("acumen", "MSc THESIS &#183; CALIBRATED ABSTENTION", TEAL)}
  {wards}
  <text x="28" y="150" fill="{DIM}" font-size="9" letter-spacing="1" font-family="{MONO}">TSAVO &#183; risk surface</text>
  <line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0-s-6}" stroke="{EDGE}" stroke-width="1.2"/>
  <line x1="{x0}" y1="{y0}" x2="{x0+s+8}" y2="{y0}" stroke="{EDGE}" stroke-width="1.2"/>
  <line x1="{x0}" y1="{y0}" x2="{x0+s}" y2="{y0-s}" stroke="{MUTED}" stroke-width="1.3"
        stroke-dasharray="4 4" opacity="0.8"/>
  {dots}
  <text x="{x0}" y="{y0+13}" fill="{DIM}" font-size="8.5" font-family="{MONO}">predicted</text>
  <text x="{x0+s+10}" y="{y0-s+4}" fill="{MUTED}" font-size="8.5" font-family="{MONO}" text-anchor="end">observed</text>
  <rect x="22" y="172" width="396" height="1" fill="{EDGE}"/>
  {metric("says 80% threat &#8594; right about 80% of the time", TEAL)}''',
               "acumen: scattered points settle onto the calibration diagonal, beside a Tsavo "
               "ward risk surface.")


def card_bedrock():
    """Liquidity tiers fill; the thin ones are flagged."""
    tiers = [("Deep", 0.22, TEAL), ("Moderate", 0.34, TEAL), ("Thin", 0.62, AMBER), ("Frozen", 0.86, ROSE)]
    rows = ""
    for i, (name, frac, col) in enumerate(tiers):
        y = 70 + i * 23
        w = int(250 * frac)
        rows += (f'<text x="22" y="{y+11}" fill="{MUTED}" font-size="10" font-family="{MONO}">{name}</text>'
                 f'<rect x="92" y="{y}" width="250" height="13" rx="3" fill="{GRID}"/>'
                 f'<rect x="92" y="{y}" width="0" height="13" rx="3" fill="{col}" opacity="0.85">'
                 f'<animate attributeName="width" values="0;{w}" dur="1.1s" begin="{0.5+i*0.2:.2f}s"'
                 f' fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="0.25 0.1 0.25 1"/></rect>'
                 f'<text x="{92+w+8}" y="{y+11}" fill="{col}" font-size="9.5" font-family="{MONO}" opacity="0">'
                 f'<animate attributeName="opacity" values="0;1" dur="0.4s" begin="{1.5+i*0.2:.2f}s" fill="freeze"/>'
                 f'{int(frac*100)}%</text>')
    return svg(CW, CH, f'''  {card_frame(CW, CH)}
  {head("bedrock", "NSE MARKET FRAGILITY MONITOR", AMBER)}
  {rows}
  <text x="22" y="168" fill="{DIM}" font-size="9" letter-spacing="1" font-family="{MONO}">SHARE OF LISTED STOCKS &#183; DAYS TO EXIT KES 10M</text>
  <rect x="22" y="178" width="396" height="1" fill="{EDGE}"/>
  {metric("67% need &gt;20 days &#183; HIGH RISK or NO CALL, never all-clear", AMBER, 198)}''',
               "bedrock: Nairobi Securities Exchange liquidity tiers filling, with the thin and "
               "frozen tiers flagged.")


def card_mvua():
    """Wards light up; one SMS goes out."""
    cells = ""
    alert = {(1, 1), (3, 0), (4, 2), (2, 3), (6, 1)}
    for i in range(8):
        for j in range(4):
            x, y = 24 + i * 23, 72 + j * 20
            on = (i, j) in alert
            col = AMBER if on else EDGE
            cells += f'<rect x="{x}" y="{y}" width="18" height="15" rx="2.5" fill="{col}" opacity="{0.9 if on else 1}">'
            if on:
                cells += (f'<animate attributeName="opacity" values="0.25;1;0.25" dur="2.8s"'
                          f' begin="{(i+j)*0.19:.2f}s" repeatCount="indefinite"/>')
            cells += "</rect>"
    return svg(CW, CH, f'''  {card_frame(CW, CH)}
  {head("mvuasmart", "WARD-LEVEL EARLY WARNING &#183; ONE SMS", TEAL)}
  {cells}
  <text x="24" y="168" fill="{DIM}" font-size="9" letter-spacing="1" font-family="{MONO}">196 WARDS &#183; 10 ALERT TYPES</text>
  <g opacity="0">
    <animate attributeName="opacity" values="0;1" dur="0.6s" begin="1.8s" fill="freeze"/>
    <rect x="232" y="64" width="186" height="58" rx="9" fill="{GRID}" stroke="{EDGE}" stroke-width="1"/>
    <path d="M 244 122 L 254 122 L 247 133 Z" fill="{GRID}" stroke="{EDGE}" stroke-width="1"/>
    <text x="244" y="84" fill="{TEAL}" font-size="9.5" font-family="{MONO}">ONYO / ALERT</text>
    <text x="244" y="100" fill="{INK}" font-size="9" font-family="{MONO}">Mvua kubwa wiki hii.</text>
    <text x="244" y="113" fill="{MUTED}" font-size="9" font-family="{MONO}">Panda mapema.</text>
  </g>
  <rect x="22" y="178" width="396" height="1" fill="{EDGE}"/>
  {metric("751 calibrated decisions a day &#183; or stays quiet", TEAL, 198)}''',
               "mvuasmart: a grid of Kenyan wards with alerts pulsing, and the single SMS that "
               "goes out in Kiswahili.")


# ================================================================ stack strip
STACK = [
    ("CORE",        TEAL,   ["Python", "NumPy", "pandas", "scikit-learn"]),
    ("DEEP LEARNING", VIOLET, ["PyTorch", "Transformers", "QLoRA", "ONNX"]),
    ("ML SYSTEMS",  TEAL,   ["MLflow", "DVC", "FastAPI", "Docker", "GitHub Actions"]),
    ("ANALYSIS",    AMBER,  ["XGBoost", "SHAP", "statsmodels", "bootstrap &amp; permutation tests"]),
    ("DATA &amp; APPS", VIOLET, ["Streamlit", "TypeScript / React", "SQL", "Google Earth Engine"]),
]


def stack():
    """The toolkit as chips that rise into place, rather than five lines of prose."""
    W, H = 900, 212
    rows, n = "", 0
    for r, (label, col, items) in enumerate(STACK):
        y = 58 + r * 29
        rows += (f'<text x="24" y="{y+14}" fill="{col}" font-size="9.5" letter-spacing="1.4" '
                 f'font-family="{MONO}">{label}</text>')
        x = 166
        for item in items:
            # Monospace advance is ~0.6em; pad 11px either side.
            plain = item.replace("&amp;", "&")
            w = int(len(plain) * 6.3) + 22
            b = 0.25 + n * 0.07
            rows += (f'<g opacity="0">'
                     f'<animate attributeName="opacity" values="0;1" dur="0.45s" begin="{b:.2f}s" fill="freeze"/>'
                     f'<animateTransform attributeName="transform" type="translate" '
                     f'values="0 7;0 0" dur="0.5s" begin="{b:.2f}s" fill="freeze" '
                     f'calcMode="spline" keyTimes="0;1" keySplines="0.25 0.1 0.25 1"/>'
                     f'<rect x="{x}" y="{y}" width="{w}" height="21" rx="5" fill="{GRID}" '
                     f'stroke="{EDGE}" stroke-width="1"/>'
                     f'<text x="{x + w/2:.1f}" y="{y+14.5}" text-anchor="middle" fill="{MUTED}" '
                     f'font-size="10.5" font-family="{MONO}">{item}</text></g>')
            x += w + 8
            n += 1
    body = f'''  <defs>
    <linearGradient id="scan" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{TEAL}" stop-opacity="0"/>
      <stop offset="0.5" stop-color="{TEAL}" stop-opacity="0.16"/>
      <stop offset="1" stop-color="{TEAL}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="strip"><rect x="2" y="2" width="{W-4}" height="{H-4}" rx="14"/></clipPath>
  </defs>
  {card_frame(W, H, 16)}
  <text x="24" y="34" fill="{INK}" font-size="12" letter-spacing="3" font-family="{MONO}">STACK</text>
  <line x1="24" y1="44" x2="876" y2="44" stroke="{EDGE}" stroke-width="1"/>
  {rows}
  <g clip-path="url(#strip)">
    <rect x="-220" y="2" width="220" height="{H-4}" fill="url(#scan)">
      <animate attributeName="x" values="-220;900" dur="6s" begin="3.4s" repeatCount="indefinite"/>
    </rect>
  </g>'''
    return svg(W, H, body, "Stack: core Python and data libraries, deep learning, ML systems, "
                           "analysis, and data applications.")


if __name__ == "__main__":
    out = Path(__file__).parent / "assets"
    out.mkdir(exist_ok=True)
    assets = {
        "banner.svg": banner(),
        "card-bluff.svg": card_bluff(),
        "card-acumen.svg": card_acumen(),
        "card-bedrock.svg": card_bedrock(),
        "card-mvuasmart.svg": card_mvua(),
        "stack.svg": stack(),
    }
    for name, data in assets.items():
        p = out / name
        p.write_text(data, encoding="utf-8")
        print(f"{name:22} {p.stat().st_size:>7,} bytes")
