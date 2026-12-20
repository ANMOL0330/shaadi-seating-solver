"""Paper-style architecture figure of the optimisation pipeline, as SVG.

    python3 scripts/make_architecture_figure.py docs/figures/optimisation-architecture.svg
"""
import sys
from html import escape

W, H = 1800, 1180
out: list[str] = []

INK = "#1d2433"
MUTED = "#5b6475"
LINE = "#8a93a6"
NAVY, TEAL, AMBER, ROSE, VIOLET = "#24456b", "#1f7a73", "#b7791f", "#a8435a", "#5a4b8a"
FILL = {NAVY: "#eef3f9", TEAL: "#ecf6f5", AMBER: "#fbf4e6", ROSE: "#f9eef1", VIOLET: "#f2f0f8"}
SANS = "Helvetica Neue, Helvetica, Arial, sans-serif"
SERIF = "STIX Two Text, Cambria, Georgia, Times New Roman, serif"


def add(s: str) -> None:
    out.append(s)


def text(x, y, s, size=15, weight=400, color=INK, anchor="start", family=SANS, italic=False, raw=False):
    style = ' font-style="italic"' if italic else ""
    body = s if raw else escape(s)
    add(f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
        f'fill="{color}" text-anchor="{anchor}" style="white-space:pre"{style}>{body}</text>')


def lines(x, y, rows, size=14, gap=None, color=INK, family=SANS, anchor="start"):
    gap = gap or size * 1.42
    for i, r in enumerate(rows):
        raw = r.startswith("§")
        text(x, y + i * gap, r[1:] if raw else r, size=size, color=color, family=family, anchor=anchor, raw=raw)
    return y + len(rows) * gap


def box(x, y, w, h, color, title=None, tag=None, dashed=False, fill=None, rx=10, stroke=1.6):
    dash = ' stroke-dasharray="6 5"' if dashed else ""
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill or FILL[color]}" '
        f'stroke="{color}" stroke-width="{stroke}"{dash}/>')
    if tag:
        add(f'<circle cx="{x + 22}" cy="{y + 24}" r="12" fill="{color}"/>')
        text(x + 22, y + 29, tag, size=13, weight=700, color="#fff", anchor="middle")
    if title:
        text(x + (44 if tag else 16), y + 30, title, size=17, weight=700, color=color)


def arrow(x1, y1, x2, y2, color=LINE, width=1.8, dashed=False, label=None, lx=None, ly=None, head="arr"):
    dash = ' stroke-dasharray="5 4"' if dashed else ""
    add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}"{dash} '
        f'marker-end="url(#{head})"/>')
    if label:
        text(lx if lx is not None else (x1 + x2) / 2, ly if ly is not None else (y1 + y2) / 2 - 7,
             label, size=12.5, color=MUTED, anchor="middle", italic=True)


def path(d, color=LINE, width=1.8, dashed=False, head="arr"):
    dash = ' stroke-dasharray="5 4"' if dashed else ""
    end = f' marker-end="url(#{head})"' if head else ""
    add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"{dash}{end}/>')


def pill(x, y, w, s, color, size=12.5):
    add(f'<rect x="{x}" y="{y}" width="{w}" height="22" rx="11" fill="#fff" stroke="{color}" stroke-width="1.2"/>')
    text(x + w / 2, y + 15.5, s, size=size, color=color, anchor="middle", weight=600)


# ---------------------------------------------------------------- canvas
add(f'<svg xmlns="http://www.w3.org/2000/svg" xml:space="preserve" viewBox="0 0 {W} {H}" width="{W}" height="{H}">')
add("<defs>")
for name, color in (("arr", LINE), ("arrN", NAVY), ("arrT", TEAL), ("arrA", AMBER), ("arrR", ROSE), ("arrV", VIOLET)):
    add(f'<marker id="{name}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" '
        f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{color}"/></marker>')
add('<filter id="sh" x="-5%" y="-5%" width="110%" height="115%"><feDropShadow dx="0" dy="1.5" stdDeviation="2" '
    'flood-color="#1d2433" flood-opacity="0.10"/></filter>')
add("</defs>")
add(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')

# Title
text(40, 52, "Shaadi Seating Solver: architecture of the optimisation pipeline", size=26, weight=700)
text(40, 80, "Hard rules are constraints of the search (never penalties); every saved plan passes an independent "
     "validator. Offline planning (top) and online, on-the-day decisions (bottom).", size=15, color=MUTED)

# Phase bands
add('<rect x="24" y="100" width="1752" height="742" rx="14" fill="#fbfcfd" stroke="#e3e7ee"/>')
text(44, 128, "I · OFFLINE PLANNING  (one solve)", size=13, weight=700, color=MUTED)
add('<rect x="24" y="862" width="1752" height="300" rx="14" fill="#fbfcfd" stroke="#e3e7ee"/>')
text(44, 890, "II · ONLINE DECISIONS  (on the day)", size=13, weight=700, color=MUTED)

# ---------------------------------------------------------------- (1) Input
X1, Y1, W1, H1 = 44, 148, 300, 430
box(X1, Y1, W1, H1, NAVY, "Problem instance", "1")
y = lines(X1 + 18, Y1 + 64, [
    "§<tspan font-family=\"" + SERIF + "\" font-style=\"italic\">E</tspan> = (G, P, T, R)",
], size=17, family=SERIF)
y = lines(X1 + 18, y + 6, [
    "Guests  g ∈ G",
    "   age, wheelchair (s(g) = 2 seats, else 1)",
    "Parties  p ∈ P  (who came together)",
    "Tables  t ∈ T  from the drawn venue",
    "   capacity cₜ, floor, (x, y)",
    "   zone: warm (elders) · normal · draughty",
    "   accessible ⇔ step-free floor",
    "Apart rules  R ⊆ G × G",
], size=14)
add(f'<line x1="{X1 + 16}" y1="{y + 2}" x2="{X1 + W1 - 16}" y2="{y + 2}" stroke="#d5dbe6"/>')
text(X1 + 18, y + 26, "Hard constraints  (standard mode)", size=14, weight=700, color=NAVY)
lines(X1 + 18, y + 48, [
    "H1  every seated guest at one table",
    "H2  Σ s(g) ≤ cₜ at every table",
    "H3  wheelchair ⇒ accessible table",
    "H4  apart pairs at different tables",
    "H5  elder (≥ 70) ⇒ not draughty",
], size=13.5, color=INK)

# ---------------------------------------------------------------- (2) Feasibility + standing
X2, Y2, W2, H2 = 384, 148, 300, 430
box(X2, Y2, W2, H2, ROSE, "Feasibility & standing", "2")
lines(X2 + 18, Y2 + 62, [
    "Necessary conditions, with reasons:",
    "  Σ s(g) ≤ Σ cₜ ;  wheelchair places;",
    "  draught-free seats for elders;",
    "  apart cliques ≤ |T| ; largest party.",
], size=13.5)
# decision diamond
cx, cy = X2 + W2 / 2, Y2 + 196
add(f'<path d="M{cx},{cy - 30} L{cx + 70},{cy} L{cx},{cy + 30} L{cx - 70},{cy} Z" fill="#fff" stroke="{ROSE}" stroke-width="1.5"/>')
text(cx, cy + 5, "feasible?", size=14, weight=700, color=ROSE, anchor="middle")
text(cx, cy - 40, "yes ⇒ S = G (everyone seated)", size=13, color=MUTED, italic=True, anchor="middle")
arrow(cx, cy + 30, cx, cy + 56, color=ROSE, head="arrR")
text(cx + 8, cy + 48, "no", size=13, color=MUTED, italic=True)
add(f'<rect x="{X2 + 14}" y="{cy + 58}" width="{W2 - 28}" height="168" rx="8" fill="#fff" stroke="{ROSE}" stroke-dasharray="5 4"/>')
text(X2 + 26, cy + 82, "choose_standing(E) → S ⊆ G", size=14, weight=700, color=ROSE)
lines(X2 + 26, cy + 106, [
    "greedy, each step kept only if the",
    "seated set S stays feasible:",
    "① wheelchair users & elders,",
    "    by points π(g) = age + 30·wc",
    "② whole parties (partly seated first)",
    "③ else members by π: youngest stand",
], size=13)

# ---------------------------------------------------------------- (3) Parallel search
X3, Y3, W3, H3 = 724, 148, 640, 430
box(X3, Y3, W3, H3, TEAL, "Parallel seeded search", "3")
text(X3 + W3 - 16, Y3 + 30, "AWS Step Functions Map · K = 4 Lambda attempts", size=13, color=MUTED, anchor="end", italic=True)
# stacked attempt cards
for k in (3, 2, 1):
    add(f'<rect x="{X3 + 22 + 9 * k}" y="{Y3 + 52 - 7 * k}" width="{W3 - 60}" height="350" rx="9" fill="#ffffff" '
        f'stroke="{TEAL}" stroke-opacity="0.35"/>')
AX, AY, AW = X3 + 22, Y3 + 52, W3 - 60
add(f'<rect x="{AX}" y="{AY}" width="{AW}" height="350" rx="9" fill="#ffffff" stroke="{TEAL}" stroke-width="1.5" filter="url(#sh)"/>')
text(AX + 16, AY + 26, "attempt k  ·  seed σₖ = σ + k  ·  budget B seconds", size=14, weight=700, color=TEAL)
# greedy
gx, gy, gw, gh = AX + 16, AY + 44, 250, 168
box(gx, gy, gw, gh, TEAL, None, rx=8, fill="#f6fbfa")
text(gx + 14, gy + 24, "3a  Greedy construction", size=14.5, weight=700, color=TEAL)
lines(gx + 14, gy + 48, [
    "most-constrained parties first:",
    "  wheelchair → elder → others,",
    "  larger first",
    "each whole party → table of least",
    "  marginal cost (+40 per scarce",
    "  warm / accessible seat reserved)",
], size=12.8)
# SA
sx, sy, sw, sh = gx + gw + 40, gy, AW - gw - 72, 168
arrow(gx + gw + 2, gy + 84, sx - 2, sy + 84, color=TEAL, head="arrT", label="x₀", ly=gy + 76)
box(sx, sy, sw, sh, TEAL, None, rx=8, fill="#f6fbfa")
text(sx + 14, sy + 24, "3b  Simulated annealing", size=14.5, weight=700, color=TEAL)
lines(sx + 14, sy + 48, [
    "neighbourhood N(x), mixed moves:",
], size=12.8)
pill(sx + 14, sy + 58, 118, "guest move 30%", TEAL)
pill(sx + 138, sy + 58, 118, "guest swap 30%", TEAL)
pill(sx + 14, sy + 86, 118, "party move 15%", TEAL)
pill(sx + 138, sy + 86, 140, "party exchange 25%", TEAL)
lines(sx + 14, sy + 132, [
    "move breaking H1–H5 ⇒ rejected",
    "Δ scored on ≤ 2 tables only",
], size=12.8)
# loop arc under SA
path(f"M{sx + sw - 30},{sy + sh + 2} C{sx + sw - 30},{sy + sh + 26} {sx + 40},{sy + sh + 26} {sx + 40},{sy + sh + 4}",
     color=TEAL, head="arrT")
text(sx + sw / 2, sy + sh + 41, "repeat n = 250 000 · B iterations", size=12, color=TEAL, anchor="middle", italic=True)
# acceptance + cooling
fy = AY + 272
add(f'<rect x="{AX + 16}" y="{fy}" width="{AW - 32}" height="68" rx="8" fill="{FILL[TEAL]}" stroke="none"/>')
text(AX + 30, fy + 26, "Metropolis:  accept if  Δ ≤ 0  or  u &lt; e<tspan baseline-shift=\"super\" font-size=\"11\">−Δ / T<tspan font-size=\"9\">k</tspan></tspan>,  u ~ U(0,1)", size=15, family=SERIF, color=INK, raw=True)
text(AX + 30, fy + 52, "Geometric cooling:  Tₖ = T₀ αᵏ,  T₀ = 6.0 → T<tspan baseline-shift=\"sub\" font-size=\"11\">end</tspan> = 0.3", size=15, family=SERIF, color=INK, raw=True)
text(AX + AW - 30, fy + 26, "keep best-so-far x*", size=13, color=TEAL, anchor="end", weight=700)
text(AX + AW - 30, fy + 52, "deterministic per (E, σₖ, B)", size=13, color=MUTED, anchor="end", italic=True)

# ---------------------------------------------------------------- (4) Select, validate, store
X4, Y4, W4 = 1398, 148, 358
box(X4, Y4, W4, 132, AMBER, "Select best attempt", "4")
lines(X4 + 18, Y4 + 60, [
    "lexicographic minimum of",
    "(J, families split, −wc elders warm,",
    " −elders warm, split distance, k)",
], size=13.5)
box(X4, Y4 + 152, W4, 128, AMBER, "Independent validator", "5")
lines(X4 + 18, Y4 + 212, [
    "re-checks H1–H5 from scratch,",
    "separate from the search's state;",
    "an invalid plan is never saved",
], size=13.5)
box(X4, Y4 + 300, W4, 130, AMBER, "Versioned plan", "6")
lines(X4 + 18, Y4 + 360, [
    "assignment x*: G∖Standing → T",
    "+ standing list, metrics, version",
    "DynamoDB, conditional write",
], size=13.5)
arrow(X4 + W4 / 2, Y4 + 133, X4 + W4 / 2, Y4 + 150, color=AMBER, head="arrA")
arrow(X4 + W4 / 2, Y4 + 281, X4 + W4 / 2, Y4 + 298, color=AMBER, head="arrA")

# main flow arrows
arrow(X1 + W1 + 2, Y1 + 215, X2 - 4, Y2 + 215, color=NAVY, head="arrN", label="E", ly=Y1 + 207)
arrow(X2 + W2 + 2, Y2 + 215, X3 - 4, Y3 + 215, color=ROSE, head="arrR", label="E[S]", ly=Y2 + 207)
arrow(X3 + W3 + 2, Y4 + 66, X4 - 4, Y4 + 66, color=TEAL, head="arrT")

# ---------------------------------------------------------------- Objective panel
OX, OY, OW, OH = 44, 604, 1712, 222
box(OX, OY, OW, OH, VIOLET, "Soft objective  J(x)  — minimised over valid plans x", "Σ")
text(OX + 30, OY + 78, "J(x)  =", size=22, family=SERIF, italic=True)
cols = [
    (OX + 130, "elder warmth", [
        "§Σ  40 · π<tspan baseline-shift=\"sub\" font-size=\"11\">e</tspan>(g)   over elders at a",
        "         normal table  (warm: 0)",
        "§π<tspan baseline-shift=\"sub\" font-size=\"11\">e</tspan>(g) = 1 + ⌊(age − 70) / 5⌋",
    ]),
    (OX + 520, "+  family cohesion", [
        "§Σ  w<tspan baseline-shift=\"sub\" font-size=\"11\">split</tspan> · ( |tables(p)| − 1 )",
        "§w<tspan baseline-shift=\"sub\" font-size=\"11\">split</tspan> = 60  (1000 with keepGroups:",
        "  split only when no table holds p)",
    ]),
    (OX + 930, "+  seat balance", [
        "2 · ( Σ load(t)²  −  L* )",
        "L* = (N − r) q² + r (q + 1)²,",
        "q, r = divmod(S, N)  → 0 when most even",
    ]),
    (OX + 1330, "incremental Δ", [
        "a move of k seats A → B:",
        "§Δ = 2·[(ℓ<tspan baseline-shift=\"sub\" font-size=\"11\">A</tspan> − k)² + (ℓ<tspan baseline-shift=\"sub\" font-size=\"11\">B</tspan> + k)²",
        "§       − ℓ<tspan baseline-shift=\"sub\" font-size=\"11\">A</tspan>² − ℓ<tspan baseline-shift=\"sub\" font-size=\"11\">B</tspan>²]  (+ local terms)",
    ]),
]
for cx_, head, rows in cols:
    text(cx_, OY + 78, head, size=15, weight=700, color=VIOLET)
    lines(cx_, OY + 108, rows, size=15, family=SERIF, gap=24)
text(OX + 30, OY + 200, "Late-RSVP repair adds 8 per moved seated guest inside the search, and ranks repaired plans "
     "lexicographically: (protected guests moved, family kept on 1 / 2 close tables, guests moved, J).",
     size=13.5, color=MUTED, italic=True)

# ---------------------------------------------------------------- Online phase
BY = 910
# Events
box(44, BY, 260, 230, NAVY, "Triggers", "7")
lines(62, BY + 64, [
    "• a seated guest is",
    "   marked “not coming”",
    "• a person asks for a seat",
    "   via the public join link:",
    "   name, age, wheelchair,",
    "   “who did you come with?”",
    "• a late family RSVPs",
], size=13.5)
# group matching
box(340, BY, 300, 230, ROSE, "Group matching", "8")
lines(358, BY + 64, [
    "answer → party p by normalised words:",
    "  1. exact party name",
    "  2. a guest's full name",
    "  3. unique party containing all words",
    "ambiguous ⇒ never guessed",
    "",
    "standing guests and requests",
    "join one waiting line L",
], size=13.5)
# priority queue
box(676, BY, 380, 230, AMBER, "Priority line", "9")
text(694, BY + 70, "π(r, t) = age", size=17, family=SERIF)
text(694, BY + 98, "         + 30 · [wheelchair]", size=17, family=SERIF)
text(694, BY + 126, "         + 25 · [party already at table t]", size=17, family=SERIF)
lines(694, BY + 160, [
    "order: π desc, then earliest request",
    "(invited standing guests first on ties)",
    "only people without a seat are ranked",
], size=13.5)
# fill
box(1092, BY, 300, 230, TEAL, "Seat assignment", "10")
lines(1110, BY + 64, [
    "freed seats at table t:",
    "  take first r ∈ L with s(r) ≤ free",
    "  and H3, H5 allowed at t;",
    "  a wheelchair place may seat two;",
    "  others keep their place in line",
    "late RSVP: local repair, ≤ 6 moves,",
    "  displacement chains, then wider SA",
    "all-or-nothing versioned save (6)",
], size=13.5)
# notify
box(1428, BY, 328, 230, VIOLET, "Notification", "11")
lines(1446, BY + 64, [
    "seat confirmed →",
    "  email via Amazon SES",
    "  WhatsApp one-tap message",
    "  status on their own join page",
    "",
    "at most 3 emails per request;",
    "a failed email never undoes a seat",
], size=13.5)
for xa, xb, c, h in ((304, 338, NAVY, "arrN"), (640, 674, ROSE, "arrR"), (1056, 1090, AMBER, "arrA"), (1392, 1426, TEAL, "arrT")):
    arrow(xa, BY + 125, xb, BY + 125, color=c, head=h)
# link from versioned plan to online phase
path(f"M{X4 + W4 - 40},{Y4 + 431} L{X4 + W4 - 40},{596}", color=AMBER, dashed=True, head=None)
path(f"M{X4 + W4 - 40},{OY + OH + 2} L{X4 + W4 - 40},{BY - 6}", color=AMBER, dashed=True, head="arrA")
text(X4 + W4 - 52, BY - 18, "current plan version", size=12.5, color=MUTED, anchor="end", italic=True)

add("</svg>")
open(sys.argv[1], "w").write("\n".join(out))
