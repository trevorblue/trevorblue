"""Generate the animated profile banner, in a dark and a light build.

Pure SMIL (<animate>, <animateTransform>, <set>). GitHub's markdown pipeline
strips <style> blocks and @keyframes, so no CSS is used anywhere; every motion
here is a declarative SMIL element nested inside the node it animates.

The picture is the argument: a forecast line is drawn left to right inside an
uncertainty band. The band widens as the horizon lengthens. Past the point
where the band is too wide to claim anything, the line stops being solid and
the model abstains instead of guessing.

    python build_svg.py
"""

from pathlib import Path

W, H = 900, 300

# The series: x, y for the central forecast, and the half-width of the band.
SERIES = [
    (40, 232, 5), (108, 221, 7), (176, 227, 9), (244, 206, 11),
    (312, 212, 13), (380, 190, 16), (448, 197, 19), (516, 178, 23),
    (584, 185, 28), (652, 167, 33), (720, 159, 40), (788, 150, 48),
    (860, 144, 57),
]
SPLIT_X = 652          # where the band grows too wide to claim anything

THEMES = {
    "dark": dict(
        bg="#0D1117", grid="#1B2430", axis="#273244",
        ink="#E6EDF3", muted="#8B949E", dim="#6E7681",
        accent="#2DD4BF", accent2="#A78BFA", warn="#FBBF24",
        band="#2DD4BF", band_op="0.13", glow="0.55",
    ),
    "light": dict(
        bg="#FFFFFF", grid="#EEF2F6", axis="#D8E0E8",
        ink="#0D1117", muted="#57606A", dim="#8B949E",
        accent="#0D9488", accent2="#7C3AED", warn="#B45309",
        band="#0D9488", band_op="0.11", glow="0.40",
    ),
}


def path_from(points):
    return "M " + " L ".join(f"{x} {y}" for x, y in points)


def build(t: dict) -> str:
    solid = [(x, y) for x, y, _ in SERIES if x <= SPLIT_X]
    dashed = [(x, y) for x, y, _ in SERIES if x >= SPLIT_X]
    upper = [(x, y - w) for x, y, w in SERIES]
    lower = [(x, y + w) for x, y, w in SERIES]
    band = (path_from(upper) + " L " +
            " L ".join(f"{x} {y}" for x, y in reversed(lower)) + " Z")

    # Vertical grid rules, faint.
    grid = "".join(
        f'<line x1="{x}" y1="86" x2="{x}" y2="262" stroke="{t["grid"]}" stroke-width="1"/>'
        for x in range(108, 861, 68)
    )
    # Horizontal rules.
    grid += "".join(
        f'<line x1="40" y1="{y}" x2="860" y2="{y}" stroke="{t["grid"]}" stroke-width="1"/>'
        for y in (110, 150, 190, 230)
    )

    # Points that pop in along the solid stretch, staggered off the line draw.
    dots = ""
    for i, (x, y) in enumerate(solid):
        begin = 0.9 + i * 0.26
        dots += (
            f'<circle cx="{x}" cy="{y}" r="3.4" fill="{t["bg"]}" '
            f'stroke="{t["accent"]}" stroke-width="2" opacity="0">'
            f'<animate attributeName="opacity" values="0;1" dur="0.35s" '
            f'begin="{begin:.2f}s" fill="freeze"/>'
            f'<animate attributeName="r" values="7;3.4" dur="0.45s" '
            f'begin="{begin:.2f}s" fill="freeze"/></circle>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Trevor Anjeyo, Data Scientist and ML Engineer. A forecast line is drawn inside a widening uncertainty band; past the point where the band is too wide, the model abstains instead of guessing.">
  <defs>
    <linearGradient id="sweep" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{t['accent']}" stop-opacity="0"/>
      <stop offset="0.5" stop-color="{t['accent']}" stop-opacity="{t['glow']}"/>
      <stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="bandfill" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{t['band']}" stop-opacity="0.04"/>
      <stop offset="0.65" stop-color="{t['band']}" stop-opacity="{t['band_op']}"/>
      <stop offset="1" stop-color="{t['warn']}" stop-opacity="0.16"/>
    </linearGradient>
    <clipPath id="nameclip"><rect x="40" y="30" width="0" height="46">
      <animate attributeName="width" values="0;470" dur="0.9s" begin="0.15s" fill="freeze"/>
    </rect></clipPath>
    <clipPath id="subclip"><rect x="40" y="66" width="0" height="26">
      <animate attributeName="width" values="0;420" dur="0.8s" begin="0.75s" fill="freeze"/>
    </rect></clipPath>
    <clipPath id="plot"><rect x="34" y="80" width="832" height="190"/></clipPath>
    <clipPath id="wipe"><rect x="34" y="78" width="0" height="194">
      <animate attributeName="width" values="0;836" dur="2.4s" begin="0.5s" fill="freeze"
               calcMode="spline" keyTimes="0;1" keySplines="0.25 0.1 0.25 1"/>
    </rect></clipPath>
    <linearGradient id="edgefade" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#fff" stop-opacity="1"/>
      <stop offset="0.86" stop-color="#fff" stop-opacity="1"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <mask id="softedge"><rect x="0" y="0" width="900" height="300" fill="url(#edgefade)"/></mask>
  </defs>

  <rect width="{W}" height="{H}" fill="{t['bg']}"/>
  <g clip-path="url(#plot)">{grid}</g>
  <line x1="40" y1="262" x2="860" y2="262" stroke="{t['axis']}" stroke-width="1.5"/>

  <!-- uncertainty band: grows open from the baseline -->
  <g clip-path="url(#plot)" mask="url(#softedge)">
    <g clip-path="url(#wipe)">
      <path d="{band}" fill="url(#bandfill)"/>
      <path d="{path_from(upper)}" fill="none" stroke="{t['band']}" stroke-width="1" opacity="0.38"/>
      <path d="{path_from(lower)}" fill="none" stroke="{t['band']}" stroke-width="1" opacity="0.38"/>
    </g>
  </g>

  <!-- the claim: solid while the band is tight -->
  <path d="{path_from(solid)}" fill="none" stroke="{t['accent']}" stroke-width="2.6"
        stroke-linecap="round" stroke-linejoin="round" pathLength="1000"
        stroke-dasharray="1000" stroke-dashoffset="1000">
    <animate attributeName="stroke-dashoffset" values="1000;0" dur="2.1s"
             begin="0.5s" fill="freeze" calcMode="spline"
             keyTimes="0;1" keySplines="0.25 0.1 0.25 1"/>
  </path>

  <!-- the abstention: dashed and dimmed once the band opens up -->
  <path d="{path_from(dashed)}" mask="url(#softedge)" fill="none" stroke="{t['dim']}" stroke-width="2"
        stroke-linecap="round" stroke-dasharray="2 7" opacity="0">
    <animate attributeName="opacity" values="0;0.95" dur="0.8s" begin="2.5s" fill="freeze"/>
  </path>

  {dots}

  <!-- the moment it stops claiming -->
  <g opacity="0">
    <animate attributeName="opacity" values="0;1" dur="0.5s" begin="2.7s" fill="freeze"/>
    <line x1="{SPLIT_X}" y1="96" x2="{SPLIT_X}" y2="262" stroke="{t['warn']}"
          stroke-width="1.2" stroke-dasharray="3 5" opacity="0.75"/>
    <circle cx="{SPLIT_X}" cy="167" r="5" fill="{t['warn']}"/>
    <circle cx="{SPLIT_X}" cy="167" r="5" fill="none" stroke="{t['warn']}" stroke-width="1.5">
      <animate attributeName="r" values="5;17" dur="2.4s" begin="3s" repeatCount="indefinite"/>
      <animate attributeName="opacity" values="0.9;0" dur="2.4s" begin="3s" repeatCount="indefinite"/>
    </circle>
    <text x="{SPLIT_X + 14}" y="113" fill="{t['warn']}" font-size="11.5" letter-spacing="1.6"
          font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace">ABSTAINS</text>
    <text x="{SPLIT_X + 14}" y="129" fill="{t['muted']}" font-size="10.5"
          font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace">evidence too thin to claim</text>
  </g>

  <!-- light sweeping along the drawn line -->
  <g clip-path="url(#plot)">
    <rect x="-150" y="80" width="150" height="190" fill="url(#sweep)" opacity="0.8">
      <animate attributeName="x" values="-150;900" dur="4.5s" begin="2.9s" repeatCount="indefinite"/>
    </rect>
  </g>

  <!-- wordmark -->
  <g clip-path="url(#nameclip)">
    <text x="40" y="64" fill="{t['ink']}" font-size="38" font-weight="700" letter-spacing="-0.6"
          font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif">TREVOR ANJEYO</text>
  </g>
  <g clip-path="url(#subclip)">
    <text x="42" y="84" fill="{t['accent']}" font-size="12.5" letter-spacing="3.4"
          font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace">DATA SCIENTIST &#183; ML ENGINEER</text>
  </g>

  <text x="860" y="52" text-anchor="end" fill="{t['muted']}" font-size="12.5"
        font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" opacity="0">
    <animate attributeName="opacity" values="0;1" dur="0.9s" begin="1.5s" fill="freeze"/>
    models that know when they don&#8217;t know</text>
  <text x="860" y="70" text-anchor="end" fill="{t['dim']}" font-size="10.5" letter-spacing="1.2"
        font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" opacity="0">
    <animate attributeName="opacity" values="0;1" dur="0.9s" begin="1.9s" fill="freeze"/>
    NAIROBI &#183; MSc DATA SCIENCE</text>

  <text x="40" y="285" fill="{t['dim']}" font-size="10" letter-spacing="1.1"
        font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" opacity="0">
    <animate attributeName="opacity" values="0;1" dur="1s" begin="3.2s" fill="freeze"/>
    forecast horizon &#8594;</text>
  <text x="860" y="285" text-anchor="end" fill="{t['dim']}" font-size="10" letter-spacing="1.1"
        font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace" opacity="0">
    <animate attributeName="opacity" values="0;1" dur="1s" begin="3.2s" fill="freeze"/>
    &#8592; 95% interval widens</text>
</svg>
'''


if __name__ == "__main__":
    out = Path(__file__).parent / "assets"
    out.mkdir(exist_ok=True)
    for name, theme in THEMES.items():
        p = out / f"banner-{name}.svg"
        p.write_text(build(theme), encoding="utf-8")
        print(f"{p.name}: {p.stat().st_size:,} bytes")
